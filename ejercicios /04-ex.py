from rich import print

for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        print("[bold underline bright_green]FizzBuzz[bold underline bright_green]")
    elif n % 3 == 0:
        print("[bold underline bright_magenta]Fizz[bold underline bright_cyan]")
    elif n % 5 == 0:
        print("[bold underline bright_yellow]Buzz[bold underline bright_yellow]")
    else:
        print(n)
