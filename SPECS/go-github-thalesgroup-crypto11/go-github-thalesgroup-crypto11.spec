# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           crypto11
%define go_import_path  github.com/ThalesGroup/crypto11

Name:           go-github-thalesgroup-crypto11
Version:        1.5.0
Release:        %autorelease
Summary:        Go crypto API implementation backed by PKCS#11
License:        MIT
URL:            https://github.com/ThalesGroup/crypto11
#!RemoteAsset:  sha256:f497c50f69df98a54b5c6bd6c0da98b78847314fec7ed3acb62701eafef68fbf
Source0:        https://github.com/ThalesGroup/crypto11/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Compile unit tests without executing live PKCS#11 SoftHSM2 token operations
# that require an initialized HSM module at /usr/lib/softhsm/libsofthsm2.so.
BuildOption(check):  -run '^$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/miekg/pkcs11)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/thales-e-security/pool)

Provides:       go(github.com/ThalesGroup/crypto11) = %{version}

Requires:       go(github.com/miekg/pkcs11)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/thales-e-security/pool)

%description
crypto11 enables access to cryptographic keys stored in PKCS#11 hardware
security modules using Go's standard crypto interfaces.

%files
%doc README.md
%license LICENCE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
