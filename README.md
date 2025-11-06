Microsoft Windows [Version 10.0.26100.6899]
(c) Microsoft Corporation. Alle Rechte vorbehalten.

C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>uv init
Initialized project `sifirdan`

C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>cursor .

C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>uv venv
Using CPython 3.13.5 interpreter at: C:\Users\goekhan.karacay\AppData\Local\Programs\Python\Python313\python.exe
Creating virtual environment at: .venv
Activate with: .venv\Scripts\activate

C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>.venv\Scripts\activate

(sifirdan) C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>
---------------------------------------
active etmek icin => .venv\Scripts\activate
====>Buraya kadar virtual envr icindi=>

====> langchain icin=>
-(sifirdan) C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>uv add langchain-mcp-adapters langgraph "langchain[openai]"
-(sifirdan) C:\Users\goekhan.karacay\Desktop\projects\mcp-servers\langchain_mcp\sifirdan>uv add python-dotenv-bunlari yapinca söyle oluyor =====>. pyproject.toml => dependencies = [
    "langchain-mcp-adapters>=0.1.12",
    "langchain[openai]>=1.0.3",
    "langgraph>=1.0.2",
    "python-dotenv>=1.2.1",
]

artik yaparsak calismali=> uv run main.py 