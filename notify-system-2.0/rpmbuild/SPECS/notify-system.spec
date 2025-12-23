Name:           notify-system
Version:        2.0
Release:        1%{?dist}
Summary:        Personal Notification System with extended intervals
License:        GPLv3+
URL:            https://github.com/user-12-40/notify-system
BuildArch:      noarch

%description
Complete personal notification system with support for minutes, hours, 
days, weeks, months and years. Includes daemon and CLI utility.

%prep
echo "Preparing build..."

%build
echo "Building..."

%install
# Создаем структуру каталогов
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/usr/lib/systemd/system
mkdir -p %{buildroot}/etc/notify-system
mkdir -p %{buildroot}/etc/sudoers.d

# Копируем файлы
install -m 755 %{_sourcedir}/notify-daemon %{buildroot}/usr/bin/
install -m 755 %{_sourcedir}/notify %{buildroot}/usr/bin/
install -m 644 %{_sourcedir}/notify-daemon.service %{buildroot}/usr/lib/systemd/system/
install -m 644 %{_sourcedir}/notify-system.conf %{buildroot}/etc/notify-system/
install -m 440 %{_sourcedir}/notify-sudo %{buildroot}/etc/sudoers.d/99-notify-system

%post
#!/bin/bash
# Создаем директории
mkdir -p /var/spool/notify
chmod 1777 /var/spool/notify
touch /var/log/notify-daemon.log
chown user-12-40:user-12-40 /var/log/notify-daemon.log

# Systemd
systemctl daemon-reload 2>/dev/null || true

echo ""
echo "========================================="
echo "Система уведомлений v2.0 установлена!"
echo ""
echo "Команды:"
echo "  notify add 'Сообщение' +10min"
echo "  notify add 'Напоминание' +3d"
echo "  notify add 'Встреча' +1w"
echo "  notify list"
echo ""
echo "Запуск демона:"
echo "  sudo systemctl start notify-daemon"
echo "========================================="

%preun
#!/bin/bash
if [ $1 -eq 0 ]; then
    systemctl stop notify-daemon 2>/dev/null
    systemctl disable notify-daemon 2>/dev/null
fi

%files
%attr(755,root,root) /usr/bin/notify-daemon
%attr(755,root,root) /usr/bin/notify
%attr(644,root,root) /usr/lib/systemd/system/notify-daemon.service
%attr(644,root,root) /etc/notify-system/notify-system.conf
%attr(440,root,root) /etc/sudoers.d/99-notify-system

%changelog
* Wed Dec 25 2024 user-12-40 <user-12-40@example.com> - 2.0-1
- Полная переработка системы
- Поддержка дней, недель, месяцев, лет
- Гарантированная доставка в консоль
- Улучшенный интерфейс CLI
