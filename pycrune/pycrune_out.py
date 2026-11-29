# pycrune, к сожалению, выдал ошибку, 

# [*] Loading: C:\project\фывфывфвфыв\tester.pyc
# [+] Parsed 352 instructions, 0 exception table entries.
# [CRITICAL ERROR] System.InvalidOperationException: Error in code object '<module>': Error executing [   620: MAKE_FUNCTION              0 ()] at index 241: Error in code object 'flatten': Error executing [    88: YIELD_VALUE
# 2 ()] at index 20: Stack underflow
#  ---> System.InvalidOperationException: Error executing [   620: MAKE_FUNCTION              0 ()] at index 241: Error in code object 'flatten': Error executing [    88: YIELD_VALUE                2 ()] at index 20: Stack underflow
#  ---> System.InvalidOperationException: Error in code object 'flatten': Error executing [    88: YIELD_VALUE
#     2 ()] at index 20: Stack underflow
#  ---> System.InvalidOperationException: Error executing [    88: YIELD_VALUE                2 ()] at index 20: Stack underflow
#  ---> System.InvalidOperationException: Stack underflow
#    at PycRune.Decompiler.SymbolicStack.Pop()
#    at PycRune.Decompiler.StructuralDecompiler.ExecuteInstruction(PythonInstruction ins, SymbolicStack stack, List`1 stmts)
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    --- End of inner exception stack trace ---
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    at PycRune.Decompiler.StructuralDecompiler.TryDecompileWhileLoop(Int32 idx, Int32 endIdx, SymbolicStack stack, StmtNode& whileStmt, Int32& nextIdx)
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    at PycRune.Decompiler.StructuralDecompiler.TryDecompileForLoop(Int32 idx, Int32 endIdx, SymbolicStack stack, StmtNode& forStmt, Int32& nextIdx)
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    at PycRune.Decompiler.StructuralDecompiler.Decompile()
#    --- End of inner exception stack trace ---
#    at PycRune.Decompiler.StructuralDecompiler.Decompile()
#    at PycRune.Decompiler.StructuralDecompiler.ExecuteInstruction(PythonInstruction ins, SymbolicStack stack, List`1 stmts)
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    --- End of inner exception stack trace ---
#    at PycRune.Decompiler.StructuralDecompiler.DecompileRange(Int32 startIdx, Int32 endIdx, SymbolicStack stack)
#    at PycRune.Decompiler.StructuralDecompiler.Decompile()
#    --- End of inner exception stack trace ---
#    at PycRune.Decompiler.StructuralDecompiler.Decompile()
#    at PycRune.Program.HandleDecompile(String[] args)
#    at PycRune.Program.Main(String[] args)