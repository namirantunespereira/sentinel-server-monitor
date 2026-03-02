import psutil
import datetime
import time

def check_server_health():
    print("🛰️ Sentinel Monitor Iniciado...")
    print("Pressione Ctrl+C para parar.\n")
    
    try:
        while True:
            # Captura o uso de CPU e Memória
            cpu_usage = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            
            # Pega a hora exata
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Monta a mensagem de log
            log_message = f"[{timestamp}] CPU: {cpu_usage}% | RAM: {memory.percent}%"
            print(log_message)

            # Regra de Negócio
            if cpu_usage > 85 or memory.percent > 85:
                print(f"⚠️ ALERTA CRÍTICO: Sobrecarga detectada! Verifique os containers/serviços.")
                
            # Espera 3 segundos antes de checar de novo
            time.sleep(3) 
            
    except KeyboardInterrupt:
        print("\n🛑 Monitoramento encerrado pelo usuário.")

if __name__ == "__main__":
    check_server_health()