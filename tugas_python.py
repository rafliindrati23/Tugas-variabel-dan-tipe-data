# ==========================================
# 1. VARIABLE
# ==========================================

name = "Rafli"
age = 20
address = "Sukabumi"
province = "Jawa Barat"
scorePython = 90.5


# ==========================================
# 2. NILAI DAN TIPE DATA
# ==========================================

print("=== NILAI DAN TIPE DATA ===")
print(name, type(name))
print(age, type(age))
print(address, type(address))
print(province, type(province))
print(scorePython, type(scorePython))


# ==========================================
# 3. CASTING
# ==========================================

print("\n=== CASTING ===")

angka_int = 10
angka_str = "20"
angka_float = 10.5
angka_bool = True

print("INT ke STR:", str(angka_int))
print("INT ke FLOAT:", float(angka_int))
print("INT ke BOOL:", bool(angka_int))

print("STR ke INT:", int(angka_str))
print("STR ke FLOAT:", float(angka_str))
print("STR ke BOOL:", bool(angka_str))

print("FLOAT ke INT:", int(angka_float))
print("FLOAT ke STR:", str(angka_float))
print("FLOAT ke BOOL:", bool(angka_float))

print("BOOL ke STR:", str(angka_bool))
print("BOOL ke INT:", int(angka_bool))
print("BOOL ke FLOAT:", float(angka_bool))


# ==========================================
# 4. SISTEM BILANGAN
# ==========================================

print("\n=== SISTEM BILANGAN ===")

desimal = 25
octal = 0o25
hexadesimal = 0x25
biner = 0b11001

print("Desimal:", desimal)
print("Octal:", octal)
print("Hexadesimal:", hexadesimal)
print("Biner:", biner)


# ==========================================
# 5. STRUKTUR DATA
# ==========================================

print("\n=== STRUKTUR DATA ===")

list_data = ["Apel", "Mangga", "Jeruk"]
print("List:", list_data)

tuple_data = ("Merah", "Hijau", "Biru")
print("Tuple:", tuple_data)

dictionary_data = {
    "nama": "Rafli",
    "umur": 20,
    "jurusan": "MPTI"
}
print("Dictionary:", dictionary_data)

list_dictionary = [
    {"nama": "Rafli", "umur": 20, "nilai": 90},
    {"nama": "Andi", "umur": 21, "nilai": 85}
]
print("List of Dictionary:", list_dictionary)