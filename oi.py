from aptindex import Packages

packages = Packages.Parseapt(
    "~/trepo/dists/trepo/stable/binary-aarch64",
    use_all_binary=False
)

# Pesquisar pacote
result = packages.search("python")

for package in result:
    print(package.name, package.version)

# Obter pacote específico
python = packages.get("python")

#print(python.description)
