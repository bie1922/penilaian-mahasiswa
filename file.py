from flask import Flask, render_template, request
app = Flask(__name__)

def hitung_nilai_akhir(tugas, uts, uas):
    return (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

def tentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = None
    if request.method == "POST":
        nama = request.form["nama"]
        tugas = float(request.form["tugas"])
        uts = float(request.form["uts"])
        uas = float(request.form["uas"])

        nilai_akhir = hitung_nilai_akhir(tugas, uts, uas)
        grade = tentukan_grade(nilai_akhir)

        hasil = {
            "nama": nama,
            "tugas": tugas,
            "uts": uts,
            "uas": uas,
            "nilai_akhir": round(nilai_akhir, 2),
            "grade": grade
        }

    return render_template("index.html", hasil=hasil)

if __name__ == "__main__":
    app.run(debug=True)
