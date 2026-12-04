%define debug_package %{nil}
%define name ocsinventory-frontend
%define version 3.1.0
%define release 1
%define buildroot %(mktemp -ud %{_tmppath}/%{name}-%{version}-%{release}-XXXXXX)

Name: %{name}
Version: %{version}
Release: %{release}%{dist}
Summary: ocsinventory-frontend

Group: Applications/Internet
License: GPLv2
URL: http://www.ocsinventory-ng.org/

Source0: %{name}-%{version}.tar.gz
Source1: ocsinventory-frontend.conf

BuildRoot: %{buildroot}
Requires: nginx
AutoReqProv: no

%description
Web UI for OCS Inventory Backend API

%prep
%setup -q -c -n %{name}-%{version}

%install
mkdir -p %{buildroot}/usr/share
cp -r ./ %{buildroot}/usr/share
mkdir -p %{buildroot}/var/log/ocsinventory-frontend
mkdir -p %{buildroot}%{_sysconfdir}/nginx/conf.d

cp %{SOURCE1} %{buildroot}%{_sysconfdir}/nginx/conf.d/ocsinventory-frontend.conf

%clean
rm -rf %{buildroot}

%pre
if [ -d /usr/share/ocsinventory-frontend/config ]; then
    echo "Before update, save ocsinventory-frontend configuration files"
    rm -rf /var/lib/ocsinventory-frontend-update
    mkdir -p /var/lib/ocsinventory-frontend-update
    cp -r /usr/share/ocsinventory-frontend/config /var/lib/ocsinventory-frontend-update/config
fi

%post
if [ -d /var/lib/ocsinventory-frontend-update/config ]; then
    echo "Restore ocsinventory-frontend configuration files"
    if cp -r /var/lib/ocsinventory-frontend-update/config/. /usr/share/ocsinventory-frontend/config/; then
        rm -rf /var/lib/ocsinventory-frontend-update
    fi
fi

chown -R nginx:nginx /usr/share/ocsinventory-frontend

echo "NOTE: the stock /etc/nginx/nginx.conf ships an inline 'server {}' block"
echo "for port 80 that is loaded before conf.d/*.conf and silently acts as"
echo "the default server, even though it lacks the 'default_server' flag."
echo "If OCS Inventory Frontend is not served on port 80, comment out that"
echo "block in /etc/nginx/nginx.conf and restart nginx."

systemctl restart nginx

%files
%defattr(644, nginx, nginx, 755)
/usr/share/ocsinventory-frontend
/var/log/ocsinventory-frontend
%config(noreplace) %{_sysconfdir}/nginx/conf.d/ocsinventory-frontend.conf

%changelog
* Fri Dec 04 2026 OCS Inventory Release Bot <ci@ocsinventory-ng.org> - 3.1.0-1
- Release 3.1.0.

* Mon Oct 12 2026 OCS Inventory Release Bot <ci@ocsinventory-ng.org> - 3.0.0-1
- Release 3.0.0.

* Wed Aug 26 2026 OCS Inventory Release Bot <ci@ocsinventory-ng.org> - 3.0.0~rc2-1
- Release 3.0.0-rc2.

* Thu Jun 04 2026 Charlene Auger <charlene.auger@ocsinventory-ng.org> - 3.0.0~rc1-1
- Initial RPM
