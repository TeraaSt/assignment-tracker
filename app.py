from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
import requests

app = Flask(__name__)

# Konfigurasi WAHA milikmu
WAHA_URL = "https://waha-dyfp0qva.wax.biz.id/api/sendText"

# Konfigurasi Tujuan Pengiriman (Sudah terkunci dengan data aslimu)
NOMOR_WA_TUJUAN = "6285725726786@c.us"
ID_GRUP_KULIAH = "120363406469362976@g.us"

HTML_LAYOUT = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Assignment Tracker - Satzz</title>
    <style>
        * { 
            margin: 0; 
            padding: 0; 
            box-sizing: border-box; 
            font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif; 
        }
        body { 
            background-color: #0f172a; 
            color: #f1f5f9; 
            padding: 3rem 1.5rem;
            display: flex;
            justify-content: center;
        }
        .container { 
            width: 100%;
            max-width: 680px; 
        }
        h1 { 
            color: #38bdf8; 
            font-size: 2rem;
            font-weight: 800;
            margin-bottom: 2rem; 
            text-align: center; 
            letter-spacing: -0.025em;
        }
        .form-box { 
            background: #1e293b; 
            padding: 2rem; 
            border-radius: 16px; 
            margin-bottom: 2.5rem; 
            border: 1px solid #334155;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1);
        }
        .form-group { 
            margin-bottom: 1.25rem; 
        }
        label { 
            display: block; 
            margin-bottom: 0.5rem; 
            color: #94a3b8; 
            font-size: 0.875rem;
            font-weight: 600;
        }
        input[type="text"], input[type="datetime-local"] { 
            width: 100%; 
            padding: 0.75rem 1rem; 
            background: #0f172a; 
            border: 1px solid #334155; 
            color: #fff; 
            border-radius: 10px; 
            font-size: 1rem;
            transition: all 0.2s ease;
        }
        input[type="text"]:focus, input[type="datetime-local"]:focus {
            outline: none;
            border-color: #38bdf8;
            box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.15);
        }
        button { 
            width: 100%;
            background: #38bdf8; 
            color: #0f172a; 
            border: none; 
            padding: 0.875rem; 
            border-radius: 10px; 
            cursor: pointer; 
            font-size: 1rem;
            font-weight: 700; 
            transition: all 0.2s ease;
            margin-top: 0.5rem;
        }
        button:hover { 
            background: #7dd3fc;
            transform: translateY(-1px);
        }
        button:active {
            transform: translateY(0);
        }
        .task-section-title {
            font-size: 1.125rem;
            font-weight: 700;
            color: #94a3b8;
            margin-bottom: 1rem;
            padding-left: 0.25rem;
        }
        .task-list { 
            display: flex; 
            flex-direction: column; 
            gap: 1rem; 
        }
        .task-card { 
            background: #1e293b; 
            padding: 1.25rem; 
            border-radius: 14px; 
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            border: 1px solid #334155; 
            border-left: 6px solid #38bdf8;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .task-info h3 { 
            font-size: 1.125rem;
            font-weight: 700;
            color: #f8fafc;
            margin-bottom: 0.4rem; 
        }
        .task-deadline {
            font-size: 0.875rem;
            color: #cbd5e1;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }
        .wa-status { 
            font-size: 0.8rem; 
            color: #38bdf8; 
            background: rgba(56, 189, 248, 0.1);
            padding: 0.25rem 0.6rem;
            border-radius: 6px;
            font-weight: 600;
            display: inline-block; 
            margin-top: 0.6rem; 
        }
    </style>
</head>
<body>

<div class="container">
    <h1>Smart Assignment Tracker</h1>

    <div class="form-box">
        <div class="form-group">
            <label>Nama Tugas / Mata Kuliah</label>
            <input type="text" id="taskName" placeholder="Contoh: Tugas Praktikum Basis Data">
        </div>
        <div class="form-group">
            <label>Waktu Batas Pengumpulan (Deadline)</label>
            <input type="datetime-local" id="taskDeadline">
        </div>
        <button onclick="addTask()">Tambah & Kirim Notif WA</button>
    </div>

    <div class="task-section-title">Daftar Tugas Aktif</div>
    <div class="task-list" id="taskList"></div>
</div>

<script>
    async function addTask() {
        const name = document.getElementById('taskName').value;
        const deadline = document.getElementById('taskDeadline').value;
        
        if(!name || !deadline) {
            alert('Isi semua data dulu ya, Tara');
            return;
        }

        try {
            const response = await fetch('/api/tugas', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ nama: name, deadline: deadline })
            });
            
            if (response.ok) {
                const taskList = document.getElementById('taskList');
                const formattedDate = new Date(deadline).toLocaleString('id-ID', { dateStyle: 'long', timeStyle: 'short' });
                
                const card = document.createElement('div');
                card.className = 'task-card';
                card.innerHTML = `
                    <div class="task-info">
                        <h3>${name}</h3>
                        <div class="task-deadline">
                            <span>🕒 Deadline:</span> ${formattedDate}
                        </div>
                        <span class="wa-status">📲 Notifikasi Terkirim (Pribadi & Grup)</span>
                    </div>
                `;
                taskList.appendChild(card);
                
                document.getElementById('taskName').value = '';
                document.getElementById('taskDeadline').value = '';
            } else {
                alert('Gagal memproses tugas di server.');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Terjadi kesalahan koneksi ke backend.');
        }
    }
</script>
</body>
</html>
"""

def kirim_notifikasi_wa(nama_tugas, deadline_str):
    headers = {
        "X-Api-Key": "2edbeqgJxgIpL9samj0eLJUPM7XI1AZj", 
        "Content-Type": "application/json"
    }
    
    # 1. KIRIM KE CHAT PRIBADI KAMU
    text_pribadi = f"""📢 *WAKTUNYA NYICIL TUGAS, TARA!* 📢

Halo Tara, tugas *{nama_tugas}* udah berhasil dicatat di sistem nih.
📅 Batas Pengumpulan: {deadline_str}

Jangan ditunda-tunda ya, yuk buruan dicicil biar nanti gak sistem kebut semalam!"""
    
    payload_pribadi = {
        "chatId": NOMOR_WA_TUJUAN,
        "text": text_pribadi,
        "session": "Alarm"
    }
    try:
        res_pribadi = requests.post(WAHA_URL, json=payload_pribadi, headers=headers)
        if res_pribadi.status_code in [200, 201]:
            print(f"--- NOTIFIKASI WA PRIBADI BERHASIL DIKIRIM ---")
        else:
            print(f"--- WAHA MENOLAK PRIBADI. Status: {res_pribadi.status_code} ---")
    except Exception as e:
        print(f"--- GAGAL TERHUBUNG KE WAHA (PRIBADI): {e} ---")

    # 2. KIRIM KE GRUP KULIAH
    text_grup = f"""📢 *INFO TUGAS GUYS!* 📢

Halo teman-teman LC, ada tugas kuliah nih. Buat yang belum garap, buruan di kerjain yaa biar ga kesusu nanti ngumpulnya:

📚 *Mata Kuliah/Tugas:* {nama_tugas}
📅 *Deadline:* {deadline_str}

Jangan lupa dimasukin ke agenda masing-masing ya. Semangat ngerjainnya, jangan sampai kelewatan!"""
    
    payload_grup = {
        "chatId": ID_GRUP_KULIAH,
        "text": text_grup,
        "session": "Alarm"
    }
    try:
        res_grup = requests.post(WAHA_URL, json=payload_grup, headers=headers)
        if res_grup.status_code in [200, 201]:
            print(f"--- NOTIFIKASI WA GRUP BERHASIL DIKIRIM ---")
        else:
            print(f"--- WAHA MENOLAK GRUP. Status: {res_grup.status_code} ---")
    except Exception as e:
        print(f"--- GAGAL TERHUBUNG KE WAHA (GRUP): {e} ---")

@app.route('/')
def index():
    return render_template_string(HTML_LAYOUT)

@app.route('/api/tugas', methods=['POST'])
def tambah_tugas():
    data = request.json
    nama = data.get('nama')
    deadline_str = data.get('deadline')
    
    if not nama or not deadline_str:
        return jsonify({"status": "error"}), 400
        
    deadline_dt = datetime.strptime(deadline_str, "%Y-%m-%dT%H:%M")
    format_tampilan = deadline_dt.strftime("%d %B %Y jam %H:%M")
    
    kirim_notifikasi_wa(nama, format_tampilan)
    
    return jsonify({"status": "success"}), 201

if __name__ == '__main__':
    app.run(port=5000, debug=True, use_reloader=False)