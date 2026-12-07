# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name                   go-qrcode
%define go_import_path          github.com/yeqown/go-qrcode
%define writer_standard_version 1.4.0

Name:           go-github-yeqown-go-qrcode
Version:        2.3.0
Release:        %autorelease
Summary:        QR code generator and image writer library for Go
License:        MIT
URL:            https://github.com/yeqown/go-qrcode
#!RemoteAsset:  sha256:b63c78da330ab7618c6e97e56cc6b99dbeb0f727edb1ba3e77882b794e6a02bb
Source0:        https://github.com/yeqown/go-qrcode/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/fogleman/gg)
BuildRequires:  go(github.com/golang/freetype)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/yeqown/reedsolomon)
BuildRequires:  go(golang.org/x/image)
BuildRequires:  go(golang.org/x/text)

Provides:       go(github.com/yeqown/go-qrcode/v2) = %{version}
Provides:       go(github.com/yeqown/go-qrcode/writer/standard) = %{writer_standard_version}

Requires:       go(github.com/fogleman/gg)
Requires:       go(github.com/golang/freetype)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/yeqown/reedsolomon)
Requires:       go(golang.org/x/image)
Requires:       go(golang.org/x/text)

%description
go-qrcode is a Go library for generating QR codes with customizable shapes,
colors, and image output formats. This repository-level package ships both the
core v2 module and the writer/standard submodule from the shared upstream tag.

%install
# Install both the root v2 module and writer/standard under their canonical
# GOPATH import paths from the single shared upstream release commit.
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/v2
for f in *.go go.mod go.sum LICENSE README.md; do
    [ -e "$f" ] && cp -a "$f" %{buildroot}%{go_sys_gopath}/%{go_import_path}/v2/
done
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/writer/standard
cp -a writer/standard/. %{buildroot}%{go_sys_gopath}/%{go_import_path}/writer/standard/
%go_generate_provides -i %{go_import_path}/v2 -v %{version}
%go_generate_provides -i %{go_import_path}/writer/standard -v %{writer_standard_version}

%check
%go_common
# Test both installed modules together in one GOPATH workspace.
install -d %{_builddir}/go/src/%{go_import_path}/v2
install -d %{_builddir}/go/src/%{go_import_path}/writer/standard
cp -a %{buildroot}%{go_sys_gopath}/%{go_import_path}/v2/. %{_builddir}/go/src/%{go_import_path}/v2/
cp -a %{buildroot}%{go_sys_gopath}/%{go_import_path}/writer/standard/. %{_builddir}/go/src/%{go_import_path}/writer/standard/
# writer_test.go writes output fixtures into ./testdata without creating it first.
mkdir -p %{_builddir}/go/src/%{go_import_path}/writer/standard/testdata
%__go test %{go_test_flags_default} %{go_import_path}/v2
%__go test %{go_test_flags_default} %{go_import_path}/writer/standard/...

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
