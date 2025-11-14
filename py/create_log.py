# TODO: Fix arrays not being logged properly bug

from ast import Import, NodeTransformer, Name, Attribute, If, Load, Store, FunctionDef, Call, While, AST, parse, unparse
from os import system
from sys import argv, stdlib_module_names
from typing import Any

PRE = "tmp/in.py" if len(argv) <= 1 else argv[1]
OUT = "tmp/out.py" if len(argv) <= 2 else argv[2]
LOG = "tmp/log.py" if len(argv) <= 3 else argv[3]

BUILTINS = dir(__builtins__)
BUILTINMOD = stdlib_module_names
with open("py/base.py") as file:
    VAR = file.read() + "\n"

class Compiler(NodeTransformer):
    def __init__(self) -> None:
        self.variables: dict[str, str] = {}
        self.__tmp_vars_used: int = 0
    
    def __create_tmp_var(self, name: str) -> str:
        var_name = f"__{self.__tmp_vars_used}"
        self.variables[var_name] = name
        self.__tmp_vars_used += 1
        return var_name
    
    def visit_Import(self, node: Import) -> Any:
        raise ValueError("No imports allowed (random functions are already imported)")

    def visit_Name(self, node: Name) -> Attribute | Name:
        self.generic_visit(node)
        
        name: str = node.id
        if name in BUILTINS or name.startswith("_"):
            return node
        
        if name.startswith("_"):
            raise ValueError("No variable names can start with '_' (suspected attempt at breakout)")
        
        if name in BUILTINMOD:
            return node

        self.variables[name] = name

        return Attribute(
            value = Name(id = name, ctx = Load()),
            attr = 'data', ctx = Store()
        )

    def visit_FunctionDef(self, node: FunctionDef) -> FunctionDef:
        self.generic_visit(node)
        node.decorator_list.append(Name(id='_logger', ctx=Load()))

        return node

    def visit_If(self, node: If) -> If:
        tmp_var = self.__create_tmp_var(unparse(node.test))
        self.generic_visit(node)

        node.test = Call(
            func=Attribute(
                value=Name(id=tmp_var, ctx=Load()),
                attr='set_data',
                ctx=Load()),
            args=[node.test]
        )
        return node

    def visit_While(self, node: While) -> While:
        tmp_var = self.__create_tmp_var(unparse(node.test))
        self.generic_visit(node)

        # print("If experession:", unparse(node.test))

        node.test = Call(
            func=Attribute(
                value=Name(id=tmp_var, ctx=Load()),
                attr='set_data',
                ctx=Load()),
            args=[node.test]
        )
        return node

def main() -> None:
    with open(PRE) as file:
        source = file.read()

    # source = ""
    # for line in base_source.splitlines():
    #     if line.strip().startswith("def "): # fix later
    #         source += " " * line.index("def ") + "@_logger" + "\n"

    #     source += line + "\n"
    
    # print(source)
    # print("---------", flush=True)
    ast: AST = parse(source)
    # print(dump(ast, indent=4))
    # print("---------", flush=True)
    c = Compiler()
    ast = c.generic_visit(ast)
    
    ret = unparse(ast)
    # print(ret)
    ret = VAR + "\n".join(
        f"{var} = _Var('{name}')"
        for var, name in c.variables.items()
    ) + "\n" + ret
    # print(ret)
    # print("---------", flush=True)
    with open(OUT, "w") as file:
        file.write(ret)
    system(f"python3 {OUT}")

if __name__ == "__main__":
    main()