import http.server
import socketserver
import os
import json

PORT = 8080
WEB_DIR = os.path.dirname(os.path.abspath(__file__))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)
    
    def do_GET(self):
        # 处理路径重写
        if self.path.startswith('/vue-qunaer-website/'):
            self.path = self.path.replace('/vue-qunaer-website/', '/')
        
        # 处理API请求
        if self.path == '/mock/dataHome.json' or self.path == '/vue-qunaer-website/mock/dataHome.json':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 读取本地mock数据
            mock_file_path = os.path.join(WEB_DIR, 'mock', 'dataHome.json')
            with open(mock_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.wfile.write(json.dumps(data).encode('utf-8'))
            return
        
        # 处理其他mock数据请求
        if self.path.startswith('/mock/') or self.path.startswith('/vue-qunaer-website/mock/'):
            # 提取文件名
            if self.path.startswith('/vue-qunaer-website/mock/'):
                file_name = self.path.replace('/vue-qunaer-website/mock/', '')
            else:
                file_name = self.path.replace('/mock/', '')
            
            # 移除查询参数
            if '?' in file_name:
                file_name = file_name.split('?')[0]
            
            mock_file_path = os.path.join(WEB_DIR, 'mock', file_name)
            
            if os.path.exists(mock_file_path):
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                with open(mock_file_path, 'r', encoding='utf-8') as f:
                    self.wfile.write(f.read().encode('utf-8'))
                return
        
        # 处理其他请求
        super().do_GET()

if __name__ == '__main__':
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"Server running at http://localhost:{PORT}/")
        print(f"Serving files from: {WEB_DIR}")
        httpd.serve_forever()
