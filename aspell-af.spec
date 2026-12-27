Summary:	Afrikaans dictionary for aspell
Summary(pl.UTF-8):	Afrykanerski słownik dla aspella
Name:		aspell-af
Version:	0.50
%define	subv	0
Release:	4
License:	LGPL
Group:		Applications/Text
Source0:	https://ftp.gnu.org/gnu/aspell/dict/af/%{name}-%{version}-%{subv}.tar.bz2
# Source0-md5:	bde617a195e70364f96eea71cf71a333
URL:		http://aspell.net/
# first release with dictionary hashes independent of size_t
BuildRequires:	aspell >= 3:0.60.8.3-2
BuildRequires:	which
Requires:	aspell >= 3:0.60.8.3-2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Afrikaans dictionary (i.e. word list) for aspell.

%description -l pl.UTF-8
Afrykanerski słownik (lista słów) dla aspella.

%prep
%setup -q -n %{name}-%{version}-%{subv}

%build
# note: configure is not autoconf-generated
./configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Copyright README
%{_prefix}/lib/aspell/*
%{_datadir}/aspell/*
