import sys

TokenDict = {
#     ## Single character tokens
    '(': 'LEFT_PAREN', ')' : 'RIGHT_PAREN', '[': 'LEFT_BRACE', ']' : 'RIGHT_BRACE',
    ',': 'COMMA', '.': 'DOT', '-': 'MINUS', '+': 'PLUS', ';': 'SEMICOLON', '/': 'SLASH', '*': 'STAR'

#     ## One or two character tokens.
#     BANG, BANG_EQUAL,
#     EQUAL, EQUAL_EQUAL,
#     GREATER, GREATER_EQUAL,
#     LESS, LESS_EQUAL,

#     ## Literals.
#     IDENTIFIER, STRING, NUMBER,

#     ## Keywords.
#     AND, CLASS, ELSE, FALSE, FUN, FOR, IF, NIL, OR,
#     PRINT, RETURN, SUPER, THIS, TRUE, VAR, WHILE,

#     EOF
}

def error(line: int, message: str) -> None:
    report(line, "", message)

def report(line: int, where: str, message: str) -> None:
    print(f"[line {line} + ] Error {where} : {message}")
    hadError = True

# def runFile(path: str) -> None:
#     run(str(path))
#     if hadError:
#         sys.exit()

def runPrompt():
    while True:
        line = input("> ")
        if (line == None): break
        run(line)

def run(source: str) -> None:
    tokens = Scanner.scan(source)

    for token in tokens:
        print(token)

def main():
    if len(sys.argv) < 3:
        print("Usage: ./your_program.sh tokenize <filename>", file=sys.stderr)
        exit(1)

    command = sys.argv[1]
    filename = sys.argv[2]

    if command != "tokenize":
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

    with open(filename) as file:
        file_contents = file.read()
        
    print(f"Here are the file contents {file_contents}")

    for char in file_contents:
        print(char)

    if file_contents:
        raise NotImplementedError("Scanner not implemented")
    else:
        print("EOF  null") # Placeholder, replace this line when implementing the scanner


if __name__ == "__main__":
    main()
