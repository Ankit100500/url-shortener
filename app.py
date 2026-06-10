from flask import Flask, redirect, request, jsonify, render_template, send_file
from database import init_db, save_url, get_url, use_url, get_all_urls, delete_url, get_analytics
import qrcode, io, re

app = Flask(__name__)

def is_valid_url(url):
    return bool(re.compile(r'^https?://.+\..+').match(url))

# Single page — serves both urls and analytics together
@app.route('/')
def home():
    urls      = get_all_urls()
    analytics = get_analytics()
    return render_template('index.html', urls=urls, analytics=analytics)

@app.route('/shorten', methods=['POST'])
def shorten():
    body       = request.get_json()
    long_url   = body.get('url', '').strip()
    custom_code = body.get('custom_code', '').strip()
    one_time   = body.get('one_time', False)

    if not long_url:
        return jsonify({'error': 'Please enter a URL'}), 400
    if not long_url.startswith('http://') and not long_url.startswith('https://'):
        long_url = 'https://' + long_url
    if not is_valid_url(long_url):
        return jsonify({'error': 'Please enter a valid URL'}), 400
    if custom_code and not re.match(r'^[a-zA-Z0-9_-]{3,20}$', custom_code):
        return jsonify({'error': 'Custom alias: 3–20 characters, letters/numbers/- only'}), 400

    code, error = save_url(long_url, custom_code if custom_code else None, one_time)
    if error:
        return jsonify({'error': error}), 400

    return jsonify({'short_url': request.host_url + code, 'code': code})

@app.route('/<code>')
def redirect_url(code):
    if code in ['qr', 'delete', 'static']:
        return 'Not found', 404
    long_url, status = get_url(code)
    if long_url:
        use_url(code, status == 'one_time')
        return redirect(long_url)
    urls = get_all_urls()
    analytics = get_analytics()
    msg = '⏰ This short link has expired!' if status == 'expired' else '❌ Short URL not found!'
    return render_template('index.html', error=msg, urls=urls, analytics=analytics)

@app.route('/delete/<code>', methods=['POST'])
def delete(code):
    delete_url(code)
    return jsonify({'success': True})

@app.route('/qr/<code>')
def qr_code(code):
    img = qrcode.make(request.host_url + code)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)