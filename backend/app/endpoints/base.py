# ========================= Auth Routes =========================
HOME_URL = '/'
REGISTER_URL = '/api/register'
LOGIN_URL = '/api/login'
LOGOUT_URL = '/api/logout'

# ========================= Admin Lot Management =========================
CREATE_LOT_URL = '/api/admin/create_lot'
GET_ALL_LOTS_URL = '/api/admin/lots'
GET_LOT_BY_ID_URL = '/api/admin/get_lot/<int:lot_id>'
EDIT_LOT_URL = '/api/admin/edit_lot/<int:lot_id>'
DELETE_LOT_URL = '/api/admin/delete_lot/<int:lot_id>'

# ========================= Admin Spot Management ========================
VIEW_SPOT_URL = '/api/admin/view_spot/<int:spot_id>'
DELETE_SPOT_URL = '/api/admin/delete_spot/<int:spot_id>'

# ========================= Admin User Management ========================
GET_ALL_USERS_URL = '/api/admin/get_users'

# ========================= Admin Summary & Reports ======================
ADMIN_SUMMARY_URL = '/api/admin/summary'
PARKING_RECORDS_URL = '/api/admin/parking_records'

# ========================= CSV Export Routes ============================
INIT_EXPORT_USERS_URL = '/api/admin/getUserInit'
DOWNLOAD_EXPORT_USERS_URL = '/api/admin/downloadUsers'

# ========================= User Routes =========================
GET_USER_LOTS_URL = '/api/user/get_lots'
GET_USER_RESERVATION_URL = '/api/user/reservation'
BOOK_SPOT_URL = '/api/user/book_spot/<int:lot_id>'
GET_USER_SPOTS_URL = '/api/user/get_spots/<int:lot_id>'
GET_RELEASE_SPOT_INFO_URL = '/api/user/release_spot/<int:reservation_id>'  # GET
CONFIRM_RELEASE_SPOT_URL = '/api/user/release_spot/<int:reservation_id>'  # POST
USER_SUMMARY_URL = '/api/user/summary'
