# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           perses
%define go_import_path  github.com/perses/perses
# Limit tests to v1 dashboard/model API packages; server, CLI, and config
# packages require additional web framework and CUE dependencies.
%define go_test_include %{shrink:
    %{go_import_path}/pkg/model/api/v1
    %{go_import_path}/pkg/model/api/v1/dashboard
    %{go_import_path}/pkg/model/api/v1/utils
}

Name:           go-github-perses-perses
Version:        0.51.1
Release:        %autorelease
Summary:        Open dashboard specification and Go API models from Perses
License:        Apache-2.0
URL:            https://github.com/perses/perses
#!RemoteAsset:  sha256:7829adf7c79bc2896ba873ca5ac7720c77f99b8c4cb72b3055363dc3b9abd6f6
Source0:        https://github.com/perses/perses/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/zitadel/oidc/v3)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(github.com/perses/perses) = %{version}

Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/prometheus/common)
Requires:       go(github.com/zitadel/oidc/v3)
Requires:       go(golang.org/x/exp)
Requires:       go(gopkg.in/yaml.v3)

%description
This package provides the Go source tree and dashboard specification model
packages from Perses.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
