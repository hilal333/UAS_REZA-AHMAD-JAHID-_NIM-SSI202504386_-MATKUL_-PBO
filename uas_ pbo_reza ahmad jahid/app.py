from flask import Flask, request, jsonify

app = Flask(__name__)
app.json.sort_keys = False
class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def to_dict(self):
        return {"nama": self.nama, "nim": self.nim, "jurusan": self.jurusan}

data_mahasiswa = []

# CREATE
@app.route('/mahasiswa', methods=['POST'])
def tambah_mahasiswa():
    data = request.json
    mhs = Mahasiswa(data['nama'], data['nim'], data['jurusan'])
    data_mahasiswa.append(mhs)
    return jsonify({"pesan": "Data berhasil ditambah", "data": mhs.to_dict()}), 201

# READ
@app.route('/mahasiswa', methods=['GET'])
def tampil_mahasiswa():
    return jsonify([m.to_dict() for m in data_mahasiswa])

# UPDATE
@app.route('/mahasiswa/<nim>', methods=['PUT'])
def ubah_mahasiswa(nim):
    data = request.json
    for m in data_mahasiswa:
        if m.nim == nim:  
            m.nama= data['nama']
            m.jurusan = data['jurusan']
            return jsonify({"pesan": "Data berhasil diubah", "data": m.to_dict()})
    return jsonify({"pesan": "Data tidak ditemukan"}), 404

# DELETE
@app.route('/mahasiswa/<nim>', methods=['DELETE'])
def hapus_mahasiswa(nim):
    for m in data_mahasiswa:
        if m.nim == nim:
            data_mahasiswa.remove(m)
            return jsonify({"pesan": "Data berhasil dihapus"})
    return jsonify({"pesan": "Data tidak ditemukan"}), 404

if __name__ == '__main__':
    app.run(debug=True)