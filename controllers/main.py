from odoo import http
from odoo.http import request
import json  # WAJIB ADA untuk parsing JSON manual di endpoint POST

class CustomApiController(http.Controller):
    # ----------------------------------------------------
    # ENDPOINT 1: GET (MENGAMBIL DATA)
    # ----------------------------------------------------
    # Kita pertahankan type='json' karena Anda sudah berhasil mengujinya
    @http.route('/custom/api/get_data', auth='public', type='json', methods=['GET'])
    def get_data_list(self):
        try:
            # Gunakan 'nama.model.kustom' (Pastikan Model ini ada!)
            records = request.env['nama.model.kustom'].sudo().search_read(
                domain=[],
                fields=['name', 'tanggal_dibuat', 'nilai']
            )
            
            return {
                'status': 'success',
                'message': 'Data berhasil diambil',
                'data': records
            }
        
        except Exception as e:
            return {
                'status': 'error',
                'message': str(e)
            }


    # ----------------------------------------------------
    # ENDPOINT 2: POST (MEMBUAT DATA BARU) - Menggunakan type='http' (Solusi Paling Handal)
    # ----------------------------------------------------
    @http.route('/custom/api/create_data', auth='user', type='http', methods=['POST'], csrf=False)
    def create_new_data(self): 
        # 1. BACA RAW BODY DARI REQUEST
        data = request.httprequest.data
        try:
            # 2. PARSE DATA RAW MENJADI DICTIONARY PYTHON
            post = json.loads(data)
        except:
            # Jika JSON tidak valid
            json_error = {'status': 'error', 'message': 'Invalid JSON format'}
            return request.make_response(json.dumps(json_error), 
                                         headers=[('Content-Type', 'application/json')], status=400)

        # DATA ANDA SEKARANG ADA DI VARIABEL 'post'
        nama_baru = post.get('name') # <<< KOREKSI: Ambil 'name' sesuai field model
        nilai_baru = post.get('nilai')

        if not nama_baru:
            # Error jika 'name' kosong
            json_error = {'status': 'error', 'message': 'Nama wajib diisi.'}
            return request.make_response(json.dumps(json_error), headers=[('Content-Type', 'application/json')], status=400)


        try:
            # Membuat record baru
            new_record = request.env['nama.model.kustom'].sudo().create({
                'name': nama_baru,
                'nilai': nilai_baru,
            })
            
            # Berhasil
            json_success = {
                'status': 'success',
                'message': 'Data berhasil dibuat',
                'id_baru': new_record.id
            }
            return request.make_response(json.dumps(json_success), headers=[('Content-Type', 'application/json')], status=200)

        except Exception as e:
            # Error server
            json_fail = {'status': 'error', 'message': 'Gagal membuat data: ' + str(e)}
            return request.make_response(json.dumps(json_fail), headers=[('Content-Type', 'application/json')], status=500)