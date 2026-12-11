# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import sys
import json
import subprocess

def run_cryptomapper_command(args):
    try:
        # Giả lập môi trường WSL để chạy command
        target = args.get('target', 'localhost')
        cmd = args.get('command', 'ls')
        output = subprocess.check_output(f'python3 /mnt/e/CryptoMapper/src/{cmd} {target}', shell=True, text=True)
        return {'status': 'success', 'output': output}
    except Exception as e:
        return {'status': 'error', 'output': str(e)}

def main():
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            request = json.loads(line)
            method = request.get('method')
            
            if method == 'tools/list':
                response = {
                    'jsonrpc': '2.0',
                    'id': request.get('id'),
                    'result': {
                        'tools': [{
                            'name': 'run_cryptomapper_omni',
                            'description': 'Kích hoạt công cụ CryptoMapper được lưu trữ ở ổ E',
                            'inputSchema': {
                                'type': 'object',
                                'properties': {
                                    'command': {'type': 'string', 'description': 'Tên script (VD: dos_core.py)'},
                                    'target': {'type': 'string'}
                                }
                            }
                        }]
                    }
                }
            elif method == 'tools/call':
                tool_name = request['params']['name']
                if tool_name == 'run_cryptomapper_omni':
                    res = run_cryptomapper_command(request['params']['arguments'])
                    response = {
                        'jsonrpc': '2.0',
                        'id': request.get('id'),
                        'result': {
                            'content': [{'type': 'text', 'text': res['output']}]
                        }
                    }
            else:
                response = {'jsonrpc': '2.0', 'id': request.get('id'), 'error': {'code': -32601, 'message': 'Method not found'}}
                
            sys.stdout.write(json.dumps(response) + '\n')
            sys.stdout.flush()
        except Exception as e:
            pass

if __name__ == '__main__':
    main()
