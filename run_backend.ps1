Set-Location -LiteralPath $PSScriptRoot\backend
python -c "from database import migrate_db; migrate_db(); import app; app.app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False, threaded=True)" *>&1 | Tee-Object -FilePath server.wrapper.log
