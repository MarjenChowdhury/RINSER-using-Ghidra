
app_functions = currentProgram.getFunctionManager().getFunctions(True)

for func in app_functions:
	print(func.getName())

