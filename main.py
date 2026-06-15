import os
import sqlite3

from dotenv import load_dotenv

from openai import OpenAI


load_dotenv(override=True)

DB_PATH = "tickets.db"


def initialize_database() -> None:
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE cities (city_name TEXT PRIMARY KEY, round_trip_price REAL)")
    conn.commit()
    conn.close()


def save_city_price(city_name, round_trip_price):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "REPLACE INTO cities (city_name, round_trip_price) VALUES (?, ?)",
        (city_name.lower(), round_trip_price),
    )
    conn.commit()
    conn.close()


def seed_city_prices() -> None:
    save_city_price("London", 299)
    save_city_price("Paris", 399)
    save_city_price("Rome", 499)
    save_city_price("Madrid", 550)
    save_city_price("Barcelona", 580)
    save_city_price("Berlin", 525)


def get_city_price(city_name: str) -> float | None:
    """Get the roundtrip ticket price to travel to the city."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT round_trip_price FROM cities WHERE city_name = ?", (city_name.lower(),))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def generate_joke_with_model(city_name: str, price: float | None) -> str:
    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    prompt = (
        "Write one short, playful airline joke. "
        f"Use this destination: {city_name.title()}. "
        f"Ticket price: {f'${price:.0f}' if price is not None else 'unknown'}. "
        "Return only the joke, no prefix or explanation."
    )

    client = OpenAI()
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You write concise, humorous airline copy."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.9,
    )
    joke = response.choices[0].message.content or ""
    return joke.strip()


def format_airline_reply(city_name: str) -> str:
    price = get_city_price(city_name)
    try:
        joke = generate_joke_with_model(city_name, price)
    except Exception:
        if price is None:
            return f"I could not find a fare for {city_name.title()}. The airline gremlins misplaced it."

        return f"A roundtrip ticket to {city_name.title()} costs ${price:.0f}. Pack light and blame the baggage fee anyway."

    if price is None:
        return f"{joke} I could not find a fare for {city_name.title()}."

    return f"{joke} A roundtrip ticket to {city_name.title()} costs ${price:.0f}."


def main() -> None:
    initialize_database()
    seed_city_prices()
    print(format_airline_reply("London"))
    print(format_airline_reply("Rome"))
    print(format_airline_reply("Madrid"))
    print(format_airline_reply("Barcelona"))
    print(format_airline_reply("Berlin"))


if __name__ == "__main__":
    main()