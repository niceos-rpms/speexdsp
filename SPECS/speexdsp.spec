Name:           speexdsp
Version:        1.2.1
Release:        1%{?dist}
Summary:        Speex DSP library for speech processing
Summary(ru):    DSP-библиотека Speex для обработки речи

License:        BSD-3-Clause
URL:            http://www.speex.org/
Source0:        http://downloads.xiph.org/releases/speex/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

# RU: speexdsp был выделен из speex в 1.2rc2; требуется версионный конфликт.
# EN: speexdsp was split from speex in 1.2rc2; a versioned conflict is required.
Conflicts:      speex <= 1.2-0.21.rc1

%description
Speex is a patent-free compression format designed especially for speech. It is
specialized for voice communications at low bit-rates in the 2-45 kbps range.
Possible applications include Voice over IP (VoIP), Internet audio streaming,
audio books, and archiving of speech data (e.g. voice mail).

This is the DSP package; see the speex package for the codec part.

%description -l ru
Speex — свободный (без патентных ограничений) формат сжатия, разработанный
специально для речи. Он ориентирован на голосовую связь при низких битрейтах
в диапазоне 2–45 кбит/с. Возможные применения: VoIP, интернет-аудио, аудиокниги
и архивирование речевых данных (например, голосовая почта).

Это пакет DSP; часть кодека находится в пакете speex.

%package        devel
Summary:        Development package for %{name}
Summary(ru):    Пакет для разработки под %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

# RU: speexdsp был выделен из speex в 1.2rc2; требуется версионный конфликт.
# EN: speexdsp was split from speex in 1.2rc2; a versioned conflict is required.
Conflicts:      speex-devel <= 1.2-0.21.rc1

%description -n %{name}-devel
Speex is a patent-free compression format designed especially for speech. This
package contains development files for %{name}.

This is the DSP package; see the speex package for the codec part.

%description -l ru -n %{name}-devel
Speex — свободный (без патентных ограничений) формат сжатия, разработанный
специально для речи. Этот пакет содержит файлы для разработки под %{name}.

Это пакет DSP; часть кодека находится в пакете speex.

%prep
%autosetup -p1

%build
%configure \
%ifarch aarch64
    --disable-neon \
%endif
    --disable-static
%make_build

%install
%make_install

# RU: Удалить libtool archives.
# EN: Remove libtool archives.
find %{buildroot} -type f -name '*.la' -delete


%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc AUTHORS TODO ChangeLog README NEWS doc/manual.pdf doc/speexdsp/manual.pdf
%{_libdir}/libspeexdsp.so.1*

%files devel
%{_datadir}/doc/speexdsp/manual.pdf
%{_includedir}/speex/
%{_libdir}/pkgconfig/speexdsp.pc
%{_libdir}/libspeexdsp.so

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
