import requests
import csv
import json

def ask_llm(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "qwen2.5:0.5b",
        "prompt": prompt,
        "stream": False
    }
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status() 
        result = response.json()
        return result.get("response", "Нет ответа от модели")
    except requests.exceptions.ConnectionError:
        return "Ошибка: Не удалось подключиться к серверу Ollama"
    except Exception as e:
        return f"Произошла ошибка: {e}"

def main():
    # Список вопросов
    questions = [
        "Что такое указатель в C++? Объясни простыми словами.",
        "В чем разница между ссылкой и указателем в C++?",
        "Что такое виртуальная функция в C++?",
        "Объясни, что делает ключевое слово 'new' в C++.",
        "Что такое конструктор класса в C++?",
        "В чем отличие между struct и class в C++?",
        "Что делает ключевое слово 'delete' в C++?",
        "Что такое наследование в C++? Приведи простой пример.",
        "Что такое полиморфизм в C++? Объясни кратко.",
        "Для чего используется ключевое слово 'virtual' в C++?"
    ]

    with open('report.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Вопрос', 'Ответ'])

        for i, question in enumerate(questions, 1):            
            answer = ask_llm(question)
            writer.writerow([question, answer])
    
    print(f"Всего обработано {len(questions)} вопросов')

if __name__ == "__main__":
    main()