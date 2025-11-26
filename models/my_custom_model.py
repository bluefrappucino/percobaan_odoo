# Lokasi: D:\percobaan\models\my_custom_model.py

from odoo import models, fields

class NamaModelKustom(models.Model):
    # INI HARUS SAMA PERSIS dengan 'nama.model.kustom' di controller Anda!
    _name = 'nama.model.kustom' 
    _description = 'Model untuk Tes Teknis'

    name = fields.Char(string='Nama', required=True)
    # Anda harus mendefinisikan field yang dipanggil di controller
    tanggal_dibuat = fields.Date(string='Tanggal Dibuat', default=fields.Date.today())
    nilai = fields.Integer(string='Nilai Angka')