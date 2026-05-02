from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from optimizer import Optimizer
from codegen import CodeGenerator

def main():
    source_code = """
    x = 10;
    y = 0;
    while (x > 0) {
        y = y + x;
        x = x - 1;
    }
    if (y == 55) {
        z = 100;
    }
    """
    print(f"--- SOURCE CODE ---\n{source_code}\n")

    print("=== PHASE 1: LEXICAL ANALYSIS ===")
    lexer = Lexer(source_code)
    tokens = []
    temp_lexer = Lexer(source_code)
    tok = temp_lexer.get_next_token()
    while tok.type != 'EOF':
        tokens.append(tok)
        tok = temp_lexer.get_next_token()
    print("Tokens (first 10):")
    for t in tokens[:10]: print(f"  {t}")
    print("  ...")
    print()

    print("=== PHASE 2: SYNTAX ANALYSIS ===")
    parser = Parser(lexer)
    ast = parser.parse()
    print("AST generated successfully! (Supports while and if nodes)\n")

    print("=== PHASE 3: SEMANTIC ANALYSIS ===")
    semantic = SemanticAnalyzer()
    semantic.analyze(ast)
    print("Semantic check passed! Variables declared properly.\n")

    print("=== PHASE 4: INTERMEDIATE CODE GENERATION ===")
    ir_gen = IRGenerator()
    ir_instructions = ir_gen.generate(ast)
    print("3-Address Code:")
    for inst in ir_instructions: print(f"  {inst}")
    print()

    print("=== PHASE 5: CODE OPTIMIZATION ===")
    optimizer = Optimizer()
    opt_instructions = optimizer.optimize(ir_instructions)
    print("Optimized 3-Address Code:")
    for inst in opt_instructions: print(f"  {inst}")
    print()

    print("=== PHASE 6: CODE GENERATION ===")
    codegen = CodeGenerator()
    assembly = codegen.generate(opt_instructions)
    print("Generated Assembly:")
    for line in assembly: print(f"  {line}")

if __name__ == "__main__":
    main()
