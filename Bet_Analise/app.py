import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
import dados.dados_bets as dados
import os

class MeuHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Rota para os dados
        if self.path == '/dados':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            todos_dados = {
                'arrecadacao': dados.dados_arrecadacao,
                'bet365': dados.dados_bet365,
                'governo': dados.dados_governo
            }
            
            self.wfile.write(json.dumps(todos_dados, ensure_ascii=False).encode('utf-8'))
            return
        
        # Rota para a página inicial
        elif self.path == '/':
            self.path = '/Bet_Analise/templates/index.html'
        
        # Arquivos estáticos (CSS, JS)
        elif self.path.startswith('/Bet_Analise/static/'):
            self.path = '.' + self.path
        
        return super().do_GET()

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = HTTPServer(('localhost', 8000), MeuHandler)
    print('🚀 Servidor rodando em: http://localhost:8000')
    print('📊 Acesse e veja a análise das bets!')
    print('🔄 Pressione CTRL+C para parar o servidor\n')
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\n👋 Servidor encerrado!')