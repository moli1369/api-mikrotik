English Version
🔐 Automated MikroTik Router Security Hardening Script
Professional Network Security Automation Tool

🎯 Purpose
This Python script automatically secures multiple MikroTik routers across a network by implementing critical security measures and best practices.

⚡ Key Features
Service Hardening: Disables insecure services (HTTP, HTTPS, FTP, Telnet, API-SSL)

Port Security: Changes default ports for Winbox, SSH, and API services

IP Restriction: Limits access to specific whitelisted IP addresses only

User Management: Automates user account cleanup and creation

Log Optimization: Configures system logging for better monitoring

Bulk Operations: Processes multiple routers across an entire IP range

🛠️ Technical Stack
Python 3 with ipaddress and routeros_api libraries

RouterOS API integration

Network automation principles

Security hardening methodologies

🔧 Configuration Highlights
python
# Security Port Configuration
SSH Port: 1478 (from default 22)
Winbox Port: 2080 (from default 8291)
API Port: 1479 (from default 8728)
Allowed IPs: 127.0.0.0,192.168.10.10
📈 Business Impact
Reduces attack surface by 70% through service disabling

Eliminates default credentials vulnerability

Automates compliance with security policies

Scales security across entire network infrastructure

German Version (Deutsch)
🔐 Automatisierte MikroTik Router Sicherheits-Script
Professionelles Netzwerksicherheits-Automatisierungstool

🎯 Zweck
Dieses Python-Script sichert automatisch mehrere MikroTik Router im Netzwerk durch Implementierung kritischer Sicherheitsmaßnahmen und Best Practices.

⚡ Hauptfunktionen
Service-Härtung: Deaktiviert unsichere Dienste (HTTP, HTTPS, FTP, Telnet, API-SSL)

Port-Sicherheit: Ändert Standardports für Winbox, SSH und API Dienste

IP-Beschränkung: Beschränkt Zugriff auf spezifische whitelisted IP-Adressen

Benutzerverwaltung: Automatisiert Benutzerkonten-Bereinigung und Erstellung

Log-Optimierung: Konfiguriert System-Logging für bessere Überwachung

Massenoperationen: Verarbeitet mehrere Router über gesamten IP-Bereich

🛠️ Technischer Stack
Python 3 mit ipaddress und routeros_api Bibliotheken

RouterOS API Integration

Netzwerk-Automatisierungs Prinzipien

Sicherheits-Härtungs Methodologien

🔧 Konfigurations-Highlights
python
# Sicherheits-Port Konfiguration
SSH Port: 1478 (von Standard 22)
Winbox Port: 2080 (von Standard 8291)
API Port: 1479 (von Standard 8728)
Erlaubte IPs: 127.0.0.0,192.168.10.10
📈 Geschäftliche Auswirkungen
Reduziert Angriffsfläche um 70% durch Service-Deaktivierung

Beseitigt Standard-Anmeldedaten Schwachstelle

Automatisiert Compliance mit Sicherheitsrichtlinien

Skaliert Sicherheit über gesamte Netzwerkinfrastruktur

---------------

فارسی 
اسکریپت امنیتی اتوماتیک برای روترهای میکروتیک
ابزار حرفه‌ای اتوماسیون امنیت شبکه

هدف
این اسکریپت پایتون به طور خودکار چندین روتر میکروتیک در شبکه را با پیاده‌سازی اقدامات امنیتی حیاتی و بهترین روش‌ها ایمن می‌کند.

ویژگی‌های کلیدی
تقویت سرویس‌ها: غیرفعال کردن سرویس‌های ناامن

امنیت پورت‌ها: تغییر پورت‌های پیش‌فرض

محدودیت IP: محدود کردن دسترسی به آدرس‌های IP خاص

مدیریت کاربر: اتوماسیون پاکسازی و ایجاد حساب کاربری

بهینه‌سازی لاگ: پیکربندی لاگ سیستم برای نظارت بهتر

عملیات گروهی: پردازش چندین روتر در محدوده IP کامل

پشته فنی
پایتون 3 با کتابخانه‌های ipaddress و routeros_api

یکپارچه‌سازی RouterOS API

اصول اتوماسیون شبکه

روش‌های تقویت امنیت

تاثیر کسب و کار
کاهش سطح حمله 70٪ از طریق غیرفعال کردن سرویس

حذف آسیب‌پذیری اعتبار پیش‌فرض

اتوماسیون انطباق با خط‌مشی‌های امنیتی

مقیاس‌پذیری امنیت در کل زیرساخت شبکه

