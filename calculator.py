import click, math, json, pathlib, os
from datetime import datetime

HISTORY_FILE = 'history.json'

@click.group()
def cli():
    """Калькулятор с историей операций."""
    pass

@cli.command()
@click.argument('expression')
def operate(expression):
    parts = expression.split()
    try:
        if len(parts) == 3:
            a = float(parts[0])
            b = float(parts[2])
            operation = parts[1]
            if operation == '+':
                answer = a + b
            elif operation == '-':
                answer = a - b
            elif operation == '*':
                answer = a * b
            elif operation == '/':
                if b == 0:
                    click.echo("Ошибка: деление на ноль", err=True)
                    return
                else:
                    answer = a / b
            else: 
                click.echo("Ошибка: неизвестная операция", err=True)
                return

        elif len(parts) == 2:
            c = float(parts[1])
            operation = parts[0]
            if operation == 'sin':
                answer = math.sin(math.radians(c))
            elif operation == 'cos':
                answer = math.cos(math.radians(c))
            else:
                click.echo("Ошибка: неизвестная операция", err=True)
                return
        else:
            click.echo("Ошибка: неверный формат выражения", err=True)
            return
    except ValueError:
        click.echo("Ошибка: некорректное число", err=True)
        return
    save_to_history(expression, answer)
    click.echo(f"Результат: {answer}")
    pass

def load_history():
    """Загружает историю из JSON-файла. Возвращает список записей."""
    if not os.path.exists(HISTORY_FILE):
        return []
    
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        click.echo(f"Предупреждение: не удалось прочитать историю ({e})", err=True)
        return []

def save_to_history(expression, result):  # ← без @clii.command()!
    """Сохраняет новую операцию в историю."""
    history = load_history()
    
    new_entry = {
        "expression": expression,
        "result": result,
        "timestamp": datetime.now().isoformat()
    }
    
    history.append(new_entry)
    
    try:
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except OSError as e:
        click.echo(f"Ошибка: не удалось сохранить историю ({e})", err=True)

@cli.command()
def history():
    """Показывает историю последних операций."""
    history_data = load_history()
    
    if not history_data:
        click.echo("История пуста.")
        return

    # Выведем последние 10 записей
    recent = history_data[-10:]
    
    click.echo("История операций:")
    click.echo("-" * 40)
    for entry in recent:
        expr = entry["expression"]
        res = entry["result"]
        ts = entry["timestamp"]
        # Обрежем timestamp до секунд
        ts_short = ts.split(".")[0]  # убираем микросекунды
        click.echo(f"[{ts_short}] {expr} = {res}")

if __name__ == '__main__':
    cli() 