#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	py.test plugin to test HTTP libraries against a local copy of httpbin
Summary(pl.UTF-8):	Wtyczka py.test do testowania bibliotek HTTP względem lokalnej kopii httpbin
Name:		python3-pytest-httpbin
Version:	2.1.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.python.org/simple/pytest-httpbin/
Source0:	https://files.pythonhosted.org/packages/source/p/pytest-httpbin/pytest_httpbin-%{version}.tar.gz
# Source0-md5:	1397b53a60b10c5a8393a450583847c8
URL:		https://github.com/kevin1024/pytest-httpbin
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	python3-setuptools >= 1:61.2
%if %{with tests}
BuildRequires:	python3-httpbin
BuildRequires:	python3-pytest
BuildRequires:	python3-requests
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
py.test plugin to test HTTP libraries against a local copy of httpbin.

%description -l pl.UTF-8
Wtyczka py.test do testowania bibliotek HTTP względem lokalnej kopii
httpbin.

%prep
%setup -q -n pytest_httpbin-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_httpbin.plugin \
%{__python3} -m pytest tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc DESCRIPTION.rst LICENSE README.md
%{py3_sitescriptdir}/pytest_httpbin
%{py3_sitescriptdir}/pytest_httpbin-%{version}.dist-info
