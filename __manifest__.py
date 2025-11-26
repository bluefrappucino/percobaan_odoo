# Lokasi: D:\percobaan\__manifest__.py

{
    'name': 'Percobaan Tes Teknis',
    'version': '1.0',
    'category': 'Tes',
    'sequence': 1,
    'summary': 'Module untuk Tes Teknis Python Odoo Internship',
    'installable': True,
    'application': True,
    'depends': ['base', 'web'], # Ketergantungan dasar Odoo
    
    # LIST SEMUA FILE XML DI SINI!
    'data': [
        # File Report XML harus masuk di sini agar Odoo tahu ada laporan baru
        'views/report.xml', 
        
        # 'views/menu_view.xml', # Contoh jika ada file view/menu lain
        # 'security/ir.model.access.csv', # Contoh file keamanan
    ],
    
    'license': 'LGPL-3',
}