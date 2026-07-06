# -*- coding: utf-8 -*-
"""
Dados iniciais (seed) da trilha de estudos em Cyber Security.
Organizados de forma LINEAR: o usuário avança módulo a módulo, do básico ao avançado.
"""

MODULES = [
    {
        "name": "Fundamentos de TI",
        "description": "A base que sustenta tudo em segurança: hardware, sistemas operacionais e redes.",
        "topics": [
            ("Hardware do computador", "CPU, memória RAM, armazenamento, placas e periféricos."),
            ("Sistemas operacionais cliente", "Windows, Linux e macOS: instalação, uso e administração básica."),
            ("Fundamentos de redes de computadores", "Como os dispositivos se comunicam em uma rede local."),
            ("Servidores e virtualização", "Conceitos de servidores físicos, VMs e hypervisors."),
            ("Central de serviços de TI (Service Desk)", "Atendimento, chamados e suporte ao usuário."),
            ("Lógica de programação básica", "Estruturas de decisão, repetição e algoritmos simples."),
        ],
    },
    {
        "name": "Certificações de Entrada",
        "description": "Certificações reconhecidas pelo mercado para validar o conhecimento inicial.",
        "topics": [
            ("CompTIA A+", "Certificação introdutória em suporte técnico e hardware."),
            ("CompTIA Network+", "Fundamentos de redes de computadores."),
            ("CompTIA Security+", "Introdução sólida aos conceitos de segurança da informação."),
            ("CCNA", "Certificação Cisco em redes e infraestrutura."),
            ("CompTIA CySA+", "Análise de segurança cibernética (nível intermediário)."),
            ("GSEC (GIAC Security Essentials)", "Certificação avançada em fundamentos de segurança."),
        ],
    },
    {
        "name": "Redes: Modelos e Protocolos",
        "description": "Entendendo como os dados trafegam e são endereçados na rede.",
        "topics": [
            ("Modelo OSI (7 camadas)", "Como as camadas de rede se organizam conceitualmente."),
            ("Modelo TCP/IP", "O modelo prático usado na internet."),
            ("Tipos de rede", "LAN, WAN, MAN e PAN."),
            ("Endereçamento IP e sub-redes", "IPv4, IPv6 e subnetting."),
            ("Protocolos TCP e UDP", "Diferenças e casos de uso."),
            ("ICMP e ARP", "Diagnóstico de rede e resolução de endereços."),
            ("DNS e DHCP", "Resolução de nomes e atribuição dinâmica de IP."),
            ("HTTP/HTTPS, FTP, SSH, Telnet", "Protocolos de aplicação mais usados."),
            ("Portas e serviços comuns", "Mapeamento de portas TCP/UDP e seus serviços."),
        ],
    },
    {
        "name": "Segurança de Redes",
        "description": "Como proteger o tráfego e o perímetro da rede.",
        "topics": [
            ("Firewalls e Next-Gen Firewalls (NGFW)", "Filtragem de tráfego e inspeção profunda de pacotes."),
            ("NIDS e NIPS", "Detecção e prevenção de intrusão em rede."),
            ("VPNs e criptografia de túneis", "Conexões seguras entre redes e usuários remotos."),
            ("Segmentação de rede e VLANs", "Isolamento lógico de segmentos de rede."),
            ("Controle de acesso: NAC, ACLs, MAC-based", "Mecanismos de controle de quem acessa a rede."),
            ("WEP, WPA, WPA2 e WPA3", "Evolução dos protocolos de segurança Wi-Fi."),
            ("EAP e PEAP", "Protocolos de autenticação extensível."),
            ("Jump Servers e Sinkholes", "Pontos de acesso controlado e redirecionamento de tráfego malicioso."),
        ],
    },
    {
        "name": "Ferramentas e Controles Comuns",
        "description": "As ferramentas do dia a dia de quem trabalha com segurança.",
        "topics": [
            ("Antivírus e EDR", "Detecção e resposta em endpoints."),
            ("DLP (Data Loss Prevention)", "Prevenção contra vazamento de dados."),
            ("Group Policy e Port Blocking", "Controle de configurações e bloqueio de portas."),
            ("Patching e gestão de vulnerabilidades", "Atualização de sistemas e correção de falhas conhecidas."),
            ("VirusTotal, urlscan.io e sandboxes", "Ferramentas de análise de arquivos e URLs suspeitos."),
            ("Segurança de endpoint", "Proteção de dispositivos finais (notebooks, desktops, servidores)."),
        ],
    },
    {
        "name": "Processo de Resposta a Incidentes",
        "description": "O ciclo completo de como lidar com um incidente de segurança.",
        "topics": [
            ("Preparação", "Planos, ferramentas e treinamento antes de um incidente."),
            ("Identificação", "Detectar que um incidente está ocorrendo."),
            ("Contenção", "Limitar o impacto do incidente."),
            ("Erradicação", "Remover a causa raiz do incidente."),
            ("Recuperação", "Restaurar sistemas e operações normais."),
            ("Lições aprendidas", "Revisão pós-incidente para evitar recorrência."),
            ("Públicos envolvidos", "Stakeholders, RH, jurídico, compliance e gestão."),
        ],
    },
    {
        "name": "Ameaças e Ataques Comuns",
        "description": "Conhecer o inimigo: os ataques mais frequentes e como funcionam.",
        "topics": [
            ("Classificação de ameaças", "Zero-day versus ameaças conhecidas."),
            ("Spoofing", "Falsificação de identidade em rede."),
            ("SQL Injection", "Injeção de comandos em bancos de dados via aplicações web."),
            ("Cross-Site Scripting (XSS)", "Injeção de scripts maliciosos em páginas web."),
            ("VLAN Hopping", "Técnica para pular entre segmentos de VLAN."),
            ("DNS Poisoning", "Envenenamento de cache DNS."),
            ("Deauth Attack", "Desautenticação forçada em redes Wi-Fi."),
            ("Replay Attack", "Reenvio de dados capturados para enganar um sistema."),
            ("Rogue Access Point", "Ponto de acesso Wi-Fi não autorizado."),
            ("Buffer Overflow", "Estouro de buffer para execução de código malicioso."),
            ("Memory Leak", "Vazamento de memória e seus riscos de segurança."),
            ("Pass the Hash", "Reutilização de hashes de credenciais para autenticação."),
            ("Directory Traversal", "Acesso a arquivos fora do diretório permitido."),
        ],
    },
    {
        "name": "Criptografia e Frameworks de Segurança",
        "description": "Bases teóricas e normativas que sustentam boas práticas de segurança.",
        "topics": [
            ("Criptografia simétrica x assimétrica", "Fundamentos e diferenças entre os dois modelos."),
            ("Hashing e integridade de dados", "Funções hash e verificação de integridade."),
            ("Certificados digitais e PKI", "Infraestrutura de chave pública."),
            ("Frameworks de segurança (NIST, ISO 27001)", "Padrões e boas práticas reconhecidas globalmente."),
            ("OWASP Top 10", "As 10 vulnerabilidades mais críticas em aplicações web."),
        ],
    },
    {
        "name": "Cloud Computing e Segurança em Nuvem",
        "description": "Segurança no contexto de ambientes em nuvem, cada vez mais comuns.",
        "topics": [
            ("Segurança na nuvem", "Conceitos e desafios específicos de ambientes em nuvem."),
            ("Diferenças entre nuvem e on-premises", "Modelo de responsabilidade compartilhada."),
            ("Infraestrutura como Código (IaC)", "Provisionamento de infraestrutura via código."),
            ("Conceito de serverless", "Computação sem gerenciamento direto de servidores."),
            ("Modelos de serviço: SaaS, PaaS, IaaS", "Diferentes níveis de responsabilidade na nuvem."),
            ("Modelos de implantação: privada, pública, híbrida", "Como a nuvem pode ser estruturada."),
            ("Provedores: AWS, GCP e Azure", "Principais provedores de nuvem do mercado."),
            ("Armazenamento em nuvem", "S3, Google Drive, OneDrive, Dropbox, iCloud e Box."),
        ],
    },
    {
        "name": "Habilidades de Programação",
        "description": "Linguagens úteis para automação, análise e desenvolvimento de ferramentas de segurança.",
        "topics": [
            ("Python", "A linguagem mais usada em automação e segurança ofensiva/defensiva."),
            ("Bash / Shell Script", "Automação em ambientes Linux."),
            ("PowerShell", "Automação e administração em ambientes Windows."),
            ("JavaScript", "Essencial para entender vulnerabilidades web (ex: XSS)."),
            ("Go", "Linguagem crescente em ferramentas de segurança e infraestrutura."),
            ("C++", "Base para entender vulnerabilidades de baixo nível (ex: buffer overflow)."),
        ],
    },
    {
        "name": "Aprendizado Contínuo e Prática",
        "description": "Segurança é uma área viva — a prática constante é o que consolida o conhecimento.",
        "topics": [
            ("CTFs (Capture The Flag)", "Competições práticas para testar e desenvolver habilidades."),
            ("Laboratórios práticos", "TryHackMe, HackTheBox e ambientes similares."),
            ("Certificações avançadas", "OSCP, CISSP, CEH e outras certificações de referência."),
            ("Comunidades e notícias de segurança", "Acompanhar tendências, CVEs e discussões da área."),
            ("Projetos open source de segurança", "Contribuir com ferramentas e pesquisas da comunidade."),
        ],
    },
]
