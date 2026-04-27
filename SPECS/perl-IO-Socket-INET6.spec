# -----------------------------------------------------------------------------
# perl-IO-Socket-INET6 — NiceOS
# -----------------------------------------------------------------------------

# RU: Опциональные тесты качества (pod/coverage/trailing-space) — по умолчанию выключены,
# RU: чтобы не раздувать зависимости базовой сборки.
# EN: Optional quality tests (pod/coverage/trailing-space) — disabled by default
# EN: to avoid inflating dependencies for the base build.
%bcond_without optional_tests

Name:           perl-IO-Socket-INET6
Version:        2.73
Release:        1%{?dist}
Summary:        Perl object interface for AF_INET/AF_INET6 domain sockets
Summary(ru):    Интерфейс Perl-объекта для сокетов AF_INET/AF_INET6

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/IO-Socket-INET6
Source0:        https://cpan.metacpan.org/modules/by-module/IO/IO-Socket-INET6-%{version}.tar.gz

# RU: Исправления тестов (практика дистрибутивов):
# RU:  - Patch0: исправляет “плохой” фрагмент теста, который скрывал ошибку
# RU:  - Patch1: устраняет случайный (flaky) провал теста при bind()
# EN: Test fixes (distribution practice):
# EN:  - Patch0: fixes a "bad" test fragment that masked an error
# EN:  - Patch1: fixes a flaky bind() test failure
Patch0:         https://src.fedoraproject.org/rpms/perl-IO-Socket-INET6/raw/rawhide/f/IO-Socket-INET6-2.72-fix_die_in_test.patch
Patch1:         https://src.fedoraproject.org/rpms/perl-IO-Socket-INET6/raw/rawhide/f/IO-Socket-INET6-2.72-bz1207174-fix_random_test_error.patch

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(Errno)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(IO::Socket)
BuildRequires:  perl(Socket)
BuildRequires:  perl(Socket6) >= 0.12
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(utf8)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

%if %{with optional_tests}
BuildRequires:  perl(Test::Pod) >= 1.14
BuildRequires:  perl(Test::Pod::Coverage) >= 1.04
BuildRequires:  perl(Test::TrailingSpace)
%endif

Requires:       perl(Carp)
Requires:       perl(Errno)
Requires:       perl(IO::Socket)
Requires:       perl(Socket)
Requires:       perl(Socket6) >= 0.12

%description
IO::Socket::INET6 provides an object-oriented interface for AF_INET and AF_INET6
domain sockets in Perl, making IPv6-capable socket usage easier.

%description -l ru
IO::Socket::INET6 предоставляет объектно-ориентированный интерфейс для работы с
сокетами доменов AF_INET и AF_INET6 в Perl, дополняя стандартные IO::Socket*
для удобной работы с IPv6.

%prep
%setup -q -n IO-Socket-INET6-%{version}
%patch -P0 -p1
%patch -P1 -p1

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install
find %{buildroot} -type f -name .packlist -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc ChangeLog README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 2.73-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
