from flask import Flask, render_template, request

app = Flask(__name__)

# Data pertanyaan dan jawaban
pertanyaan = {
    1: {"soal": "Siapakah penemu Python?", "jawaban": "Guido van Rossum", "bahasa": "Python"},
    2: {"soal": "Apa singkatan dari HTML?", "jawaban": "HyperText Markup Language", "bahasa": "HTML"},
    3: {"soal": "Apa singkatan dari CSS?", "jawaban": "Cascading Style Sheets", "bahasa": "CSS"}
    # Tambahkan pertanyaan lainnya di sini
}

@app.route('/')
def index():
    return render_template('index.html', pertanyaan=pertanyaan)

@app.route('/cekjawaban', methods=['POST'])
def cek_jawaban():
    jawaban_user = request.form['jawaban']
    nomor_soal = int(request.form['nomor_soal'])
    jawaban_benar = pertanyaan[nomor_soal]['jawaban']
    bahasa = pertanyaan[nomor_soal]['bahasa']

    if jawaban_user.lower() == jawaban_benar.lower():
        jawaban = "Benar!"
    else:
        jawaban = f"Salah. Jawaban yang benar untuk {bahasa} adalah: {jawaban_benar}"

    return jawaban

if __name__ == '__main__':
    app.run(debug=True)
