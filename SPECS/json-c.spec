%bcond_with     32bit
%{!?_pkgdocdir:%global _pkgdocdir %{_docdir}/%{name}-%{version}}

# RU: Не хотим случайных SONAME-бампов.
# EN: Avoid accidental SONAME bumps.
%global so_ver    5

# RU: Релизы помечаются датой.
# EN: Releases are tagged with a date.
%global reldate   20240915

Name:           json-c
Version:        0.18
Release:        1%{?dist}
Summary:        JSON implementation in C
Summary(ru):    Реализация JSON на языке C
License:        MIT
URL:            https://github.com/%{name}/%{name}
Source0:        %{url}/archive/%{name}-%{version}-%{reldate}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/json-c/raw/rawhide/f/json-c-0.18-utf8-validation.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  gcc
BuildRequires:  ninja-build

%description
json-c provides a reference-counted object model for constructing JSON objects
in C, serializing them to JSON text, and parsing JSON text back into C data
structures. It aims to conform to RFC 7159.

%description -l ru
json-c предоставляет модель объектов со счётчиком ссылок для создания
JSON-объектов на C, сериализации в текст JSON и разбора текста JSON обратно в
структуры данных C. Стремится соответствовать RFC 7159.

%package        devel
Summary:        Development files for json-c
Summary(ru):    Файлы разработки для json-c
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Libraries, headers, and build metadata for developing applications using json-c.

%description -l ru -n %{name}-devel
Библиотеки, заголовочные файлы и метаданные сборки для разработки приложений с
json-c.

%package        doc
Summary:        Reference manual for json-c
Summary(ru):    Справочная документация для json-c
BuildArch:      noarch

%description -n %{name}-doc
Reference manual (HTML) for json-c.

%description -l ru -n %{name}-doc
Справочная документация (HTML) для json-c.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n %{name}-%{name}-%{version}-%{reldate} -p1
sed -i 's/VERSION 2.8/VERSION 4.0/' apps/CMakeLists.txt  &&
sed -i 's/VERSION 3.9/VERSION 4.0/' tests/CMakeLists.txt

# RU: Удаляем предсобранную HTML-документацию.
# EN: Remove prebuilt HTML documentation.
rm -rf doc/html

# RU: Обновляем Doxyfile (генерация актуальных значений по умолчанию).
# EN: Refresh the Doxyfile (regenerate defaults).
doxygen -s -u doc/Doxyfile.in

%build
%cmake \
    -DBUILD_STATIC_LIBS:BOOL=OFF \
    -DCMAKE_BUILD_TYPE:STRING=Release \
    -DDISABLE_BSYMBOLIC:BOOL=OFF \
    -DDISABLE_WERROR:BOOL=ON \
    -DENABLE_RDRAND:BOOL=ON \
    -DENABLE_THREADING:BOOL=ON \
    -DBUILD_APPS=OFF

%cmake_build --target all doc

%cmake32 \
    -DBUILD_STATIC_LIBS:BOOL=OFF \
    -DCMAKE_BUILD_TYPE:STRING=Release \
    -DDISABLE_BSYMBOLIC:BOOL=OFF \
    -DDISABLE_WERROR:BOOL=ON \
    -DENABLE_RDRAND:BOOL=ON \
    -DENABLE_THREADING:BOOL=ON \
    -DBUILD_APPS=OFF

%cmake32_build --target all doc

%install
%cmake_install
%cmake32_install

# RU: Устанавливаем сгенерированную документацию.
# EN: Install generated documentation.
mkdir -p %{buildroot}%{_pkgdocdir}
cp -a %{__cmake_builddir}/doc/html ChangeLog README README.* %{buildroot}%{_pkgdocdir}

%check
%ctest

%ldconfig_scriptlets

%files
%defattr(-,root,root,-)
%license AUTHORS
%license COPYING
%{_libdir}/lib%{name}.so.%{so_ver}*

%files -n %{name}-devel
%defattr(-,root,root,-)
%doc %dir %{_pkgdocdir}
%doc %{_pkgdocdir}/ChangeLog
%doc %{_pkgdocdir}/README*
%{_includedir}/%{name}
%{_libdir}/cmake/%{name}
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%files -n %{name}-doc
%defattr(-,root,root,-)
%doc %{_pkgdocdir}

%files_32bit

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.18-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
