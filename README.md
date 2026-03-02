# Sentinel Server Monitor

Prova de Conceito (PoC) de um script de monitoramento de infraestrutura. 

## Sobre o Projeto
Em ambientes críticos, servidores e containers (como instâncias AWS ou Docker) precisam de monitoramento constante. Este script em Python foi desenvolvido para automatizar a checagem da "saúde" do servidor.

## O que ele faz?
- Monitora o consumo de **CPU** e **Memória RAM** em tempo real.
- Gera logs com *timestamps* (data e hora precisas).
- Dispara alertas visuais caso o consumo ultrapasse 85% de capacidade.

## Tecnologias Utilizadas
- **Python 3**
- Biblioteca **psutil** (System and process utilities)
- Lógica de automação de rotinas (DevOps)