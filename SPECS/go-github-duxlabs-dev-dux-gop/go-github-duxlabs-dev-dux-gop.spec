# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dux-gop
%define go_import_path  github.com/duxlabs-dev/dux-gop
%define commit_id       b2331e7fc9b77fe4a47dc41eef0a6aa67a92e9d1

Name:           go-github-duxlabs-dev-dux-gop
Version:        1.6.2+git20261209.b2331e7
Release:        %autorelease
Summary:        Go system monitoring library and metrics provider for Dux Labs
License:        MIT
URL:            https://github.com/duxlabs-dev/dux-gop
#!RemoteAsset:  sha256:161c1a4e4890621011c1c042da7943a1446c6d24ed9fa76aded529d286a1bc3f
Source0:        https://github.com/duxlabs-dev/dux-gop/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/caarlos0/env/v11)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/danielgtaylor/huma/v2)
BuildRequires:  go(github.com/duxlabs-dev/dux-go)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/shirou/gopsutil/v4)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/duxlabs-dev/dux-gop) = %{version}

Requires:       go(github.com/caarlos0/env/v11)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/danielgtaylor/huma/v2)
Requires:       go(github.com/duxlabs-dev/dux-go)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/shirou/gopsutil/v4)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)

%description
dux-gop provides Go packages for collecting CPU, memory, disk, network,
sensor, and process metrics used by DankMaterialShell.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
