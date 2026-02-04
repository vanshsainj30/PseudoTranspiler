import lexer
import parser
import semantic
import codegen

if __name__ == "__main__":

    print("Enter\n 1. TO input from terminal\n 2. To input from file")
    print("Enter your choice : ")
    choice = input()

    if choice == '1' or choice == '2':
        data = ""

        # ---- Input handling ----
        if choice == '1':
            print("Enter your pseudocode (end with a blank line):")
            lines = []
            while True:
                line = input()
                if line.strip() == "":
                    break
                lines.append(line)
            data = "\n".join(lines) + "\n"
        else:
            try:
                with open('input.txt', 'r') as file:
                    data = file.read()
            except FileNotFoundError:
                print("Make an input.txt file (exact name required)")
                exit()

        # ---- Lexer ----
        lexer.lexer.input(data)
        print('*********************************************************')
        print("\nTokens : Each token has a type , value , lex no : think of it as row no , lexpos : think of it as column no\n")

        for token in lexer.lexer:
            print(f"Type: {token.type}")
            print("        Value:", end=" ")
            print("newline" if token.value == '\n' else token.value)
            print(f"        line no: {token.lineno}")
            print(f"        lexpos: {token.lexpos}")

        if lexer.lexer.errors > 0:
            for i in lexer.lexer.errorList:
                print(i)
            exit(1)

        # ---- Parser ----
        print('*********************************************************')
        try:
            ast = parser.parser.parse(data, lexer=lexer.lexer)
        except Exception as e:
            print("Caught an error:", e)
            for i in parser.parser.errorList:
                print(i)
            exit(1)

        # REMOVE ASTVISUAL (before)
        # print("AST:")
        # asttext = AstVisual.visualizeText(ast)
        # for i in asttext:
        #     print(i)
        # print()
        # AstVisual.visualizeGraph(ast)
        # print()

        # ---- Semantic Analysis ----
        if semantic.SemanticAnalysis(ast):
            print("AST is Semantically correct")
        else:
            print("AST is Semantically not correct")
            exit()

        # ---- Code Generation ----
        try:
            PythonCode = codegen.CodeGenerator(ast)
            print("Corresponding Python Code : \n")
            print(PythonCode)

            try:
                with open('output.py', 'w') as file:
                    file.write(PythonCode)
            except FileNotFoundError:
                print("Could not write output.py")
                exit()

        except Exception as e:
            print("Caught an error while generating:", e)

    else:
        print("Enter valid choice")
