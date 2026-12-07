# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oidc
%define go_import_path  github.com/zitadel/oidc/v3
# Limit tests to core OIDC and crypto packages; server/client and example
# subpackages require additional optional web router and logging dependencies.
%define go_test_include %{shrink:
    %{go_import_path}/pkg/crypto
    %{go_import_path}/pkg/oidc
}

Name:           go-github-zitadel-oidc-v3
Version:        3.38.1
Release:        %autorelease
Summary:        OpenID Connect (OIDC) client and server library for Go
License:        Apache-2.0
URL:            https://github.com/zitadel/oidc
#!RemoteAsset:  sha256:aedbe18e09a425ceb45aa636e17841cf84e7ff8d67d6022f471252cb62bccc7f
Source0:        https://github.com/zitadel/oidc/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Newer go-jose/v4 rejects unsupported signature algorithms during ParseSigned rather than returning ErrSignatureUnsupportedAlg.
BuildOption(check):  -skip '^TestCheckSignature/unsupported_sigAlg$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/muhlemmer/gu)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/zitadel/schema)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/text)

Provides:       go(github.com/zitadel/oidc/v3) = %{version}

Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/muhlemmer/gu)
Requires:       go(github.com/zitadel/schema)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/text)

%description
This package provides the OpenID Connect (OIDC) v3 library for Go by ZITADEL.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
