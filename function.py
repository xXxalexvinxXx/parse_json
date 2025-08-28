def parse(response: dict) -> list[str]:
    try:
        results = response.get('people', {}).get('result', [])
        logins = [person.get('login', '') for person in results if person.get('login')]
        return logins
        
    except (KeyError, AttributeError, TypeError) as e:
        print(f"Ошибка при парсинге ответа: {e}")
        return []
