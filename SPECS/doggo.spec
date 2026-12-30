%define debug_package %{nil}

Name:           doggo
Version:        1.5.1
Release:        1%{?dist}
Summary:        Command-line DNS Client for Humans. Written in Golang
Group:          Applications/System
License:        GPL3
URL:            https://doggo.mrkaran.dev/
Source:         https://github.com/mr-karan/%{name}/archive/refs/tags/v%{version}.tar.gz
BuildRequires:  golang

%description
doggo is a modern command-line DNS client (like dig) written in Golang. It outputs
information in a neat concise manner and supports protocols like DoH, DoT, DoQ, and
DNSCrypt as well.

%prep
%setup -q -n %{name}-%{version}

%build
make build-cli

%install
install -Dm0755 %{_builddir}/%{name}-%{version}/bin/%{name}.bin %{buildroot}%{_bindir}/%{name}

%files
%{_bindir}/%{name}

%changelog
* Wed Dec 30 2026 Jamie Curnow <jc@jc21.com> 1.5.1-1
- https://github.com/mr-karan/doggo/releases/tag/v1.5.1

* Tue Dec 15 2026 Jamie Curnow <jc@jc21.com> 1.5.0-1
- https://github.com/mr-karan/doggo/releases/tag/v1.5.0

* Tue Nov 3 2026 Jamie Curnow <jc@jc21.com> 1.4.2-1
- https://github.com/mr-karan/doggo/releases/tag/v1.4.2

* Tue Oct 13 2026 Jamie Curnow <jc@jc21.com> 1.4.1-1
- https://github.com/mr-karan/doggo/releases/tag/v1.4.1

* Tue Sep 1 2026 Jamie Curnow <jc@jc21.com> 1.4.0-1
- https://github.com/mr-karan/doggo/releases/tag/v1.4.0

* Sat Aug 8 2026 Jamie Curnow <jc@jc21.com> 1.3.0-1
- https://github.com/mr-karan/doggo/releases/tag/v1.3.0

* Fri Aug 7 2026 Jamie Curnow <jc@jc21.com> 1.2.1-1
- https://github.com/mr-karan/doggo/releases/tag/v1.2.1

* Tue Jun 23 2026 Jamie Curnow <jc@jc21.com> 1.2.0-1
- https://github.com/mr-karan/doggo/releases/tag/v1.2.0

* Tue May 26 2026 Jamie Curnow <jc@jc21.com> 1.1.7-1
- https://github.com/mr-karan/doggo/releases/tag/v1.1.7

* Fri May 22 2026 Jamie Curnow <jc@jc21.com> 1.1.6-1
- https://github.com/mr-karan/doggo/releases/tag/v1.1.6

* Wed Feb 25 2026 Jamie Curnow <jc@jc21.com> 1.1.5-1
- https://github.com/mr-karan/doggo/releases/tag/v1.1.5

* Fri Feb 6 2026 Jamie Curnow <jc@jc21.com> 1.1.4-1
- https://github.com/mr-karan/doggo/releases/tag/v1.1.4
