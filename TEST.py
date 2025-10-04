from faker import Faker

# Crear instancia de Faker
fake = Faker('es_MX')  # Localización mexicana

# Generar perfil falso
perfil = {
    "Nombre completo": fake.name(),
    "Fecha de nacimiento": fake.date_of_birth(minimum_age=18, maximum_age=65).strftime("%d/%m/%Y"),
    "Correo electrónico": fake.email(),
    "Teléfono": fake.phone_number(),
    "Dirección": fake.address(),
    "Empresa": fake.company(),
    "Puesto": fake.job(),
    "RFC": fake.bothify(text='????######'),
    "Biografía breve": fake.text(max_nb_chars=200)
}

# Mostrar el perfil
print("📄 Perfil falso generado:\n")
for clave, valor in perfil.items():
    print(f"{clave}: {valor}")