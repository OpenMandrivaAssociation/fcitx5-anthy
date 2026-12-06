Summary:	Anthy (Japanese IM) plugin for fcitx5
Name:		fcitx5-anthy
Version:	5.1.12
Release:	1
Source0:	https://github.com/fcitx/fcitx5-anthy/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
URL:		https://github.com/fcitx/fcitx5-anthy
License:	GPL-2.0-or-later
Group:		System/Internationalization
BuildRequires:	cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconfig(Fcitx5Core)
BuildRequires:  gettext
BuildRequires:  pkgconfig(anthy)

# https://github.com/OpenMandrivaAssociation/distribution/issues/2918
# https://github.com/OpenMandrivaAssociation/distribution/issues/3442
Requires: locales-extra-charsets anthy

%description
Anthy (Japanese IM) plugin for fcitx5.

%prep
%autosetup -p1
%cmake -G Ninja

%build
%ninja_build -C build

%install
%ninja_install -C build
%find_lang %name

%files -f %name.lang
%license LICENSES/*
%{_libdir}/fcitx5/libanthy.so
%{_datadir}/fcitx5/addon/anthy.conf
%{_datadir}/fcitx5/anthy/*
%{_datadir}/fcitx5/inputmethod/anthy.conf
%{_datadir}/icons/hicolor/*/*/*
%{_datadir}/metainfo/org.fcitx.Fcitx5.Addon.Anthy.metainfo.xml
