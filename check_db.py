import sqlite3
import os

db_path = r'e:\抖音监控\监控系统\douyin-main\temp_data\users\MS4wLjABAAAABF-5EvorTy_tdI7eYmL2Mf0JdDQX6SHUtTkbgsfx13uJHWbiIftkY5Dh6je5brJ4\monitor_data.db'

if not os.path.exists(db_path):
    print(f"数据库文件不存在: {db_path}")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

try:
    cursor.execute('SELECT COUNT(*) FROM videos')
    video_count = cursor.fetchone()[0]
    print(f'视频数量: {video_count}')

    cursor.execute('SELECT COUNT(*) FROM following_accounts')
    account_count = cursor.fetchone()[0]
    print(f'账号数量: {account_count}')

    cursor.execute('SELECT COUNT(*) FROM following_accounts WHERE is_monitoring = 1')
    monitoring_count = cursor.fetchone()[0]
    print(f'监控中账号数量: {monitoring_count}')

    if video_count > 0:
        cursor.execute('SELECT * FROM videos LIMIT 3')
        videos = cursor.fetchall()
        print('\n前3条视频数据:')
        for video in videos:
            print(f'  - {video}')

except Exception as e:
    print(f"查询数据库失败: {e}")
finally:
    conn.close()