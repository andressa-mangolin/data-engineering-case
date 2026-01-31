import os

# Estrutura de pastas
folders = [
    "infra",
    "pipeline",
    "utils",
    os.path.join("data", "input")
]



# Arquivos na raiz
root_files = [
    "main.py",
    "README.md",
    "requirements.txt",
    ".gitignore",
    ".env"
]



# Arquivos dentro das pastas
files_in_folders = {
    "infra": ["test_s3.py"],
    "pipeline": [
        "ingestion_raw.py",
        "stage_clientes.py",
        "stage_enderecos.py",
        "analytics_clientes.py",
        "__init__.py"
    ],
    "utils": [
        "validations.py",
        "spark.py",
        "logger.py",
        "__init__.py"
    ]
}

# Criar pastas
for folder in folders:
    os.makedirs(folder, exist_ok=True)


# Criar arquivos na raiz
for file in root_files:
    open(file, "a").close()



# Criar arquivos dentro das pastas
for folder, files in files_in_folders.items():
    for file in files:
        path = os.path.join(folder, file)
        open(path, "a").close()

print("Estrutura do projeto criada com sucesso!")
