Summary:	Easy to use object-oriented thread pool framework
Name:		python-threadpool
Version:	1.3.2
Release:	1
License:	MIT
Group:		Development/Python
URL:		http://chrisarndt.de/projects/threadpool/
Source0:	https://files.pythonhosted.org/packages/1f/0f/e14266504330f08e8cddfe1bc03198a94193770c6740a4836985e8a64b5f/threadpool-%{version}.tar.bz2
BuildRequires:	python%{pyver}dist(setuptools)
BuildArch:	noarch

%description
A thread pool is an object that maintains a pool of worker threads to perform
time consuming operations in parallel. It assigns jobs to the threads by
putting them in a work request queue, where they are picked up by the next
available thread.

%prep
%setup -qn threadpool-%{version}

%build
%py_build

%install
%py_install

%files
%doc CHANGELOG.txt README.rst
%{python_sitelib}/threadpool.py
%{python_sitelib}/__pycache__/threadpool*
%{python_sitelib}/threadpool-%{version}*.egg-info
