# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dux-go
%define go_import_path  github.com/duxlabs-dev/dux-go
%define commit_id       699311effba8d3904fd297538466d2e2d887fed3

Name:           go-github-duxlabs-dev-dux-go
Version:        1.6.2+git20261209.699311e
Release:        %autorelease
Summary:        Common Go modules used by DankMaterialShell and the Dux Labs suite
License:        MIT
URL:            https://github.com/duxlabs-dev/dux-go
#!RemoteAsset:  sha256:a9907f3752d9b7e54e8449b13026c57a3bf4f7bf8d6c0944ee937a12f87aaf68
Source0:        https://github.com/duxlabs-dev/dux-go/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Downstream architecture fix: disable FMA contraction in CIELAB L* conversion
# so pure black evaluates to 0.0 instead of -6.22e-16 on riscv64.
Patch2000:      2000-material-color-avoid-fma-underflow-for-zero-lstar.patch

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/charmbracelet/log)
BuildRequires:  go(github.com/danielgtaylor/huma/v2)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/godbus/dbus/v5)
BuildRequires:  go(github.com/gorilla/schema)
BuildRequires:  go(github.com/iancoleman/strcase)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/image)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(mvdan.cc/gofumpt/format)

Provides:       go(github.com/duxlabs-dev/dux-go) = %{version}

Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/charmbracelet/log)
Requires:       go(github.com/danielgtaylor/huma/v2)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/godbus/dbus/v5)
Requires:       go(github.com/gorilla/schema)
Requires:       go(github.com/iancoleman/strcase)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/muesli/termenv)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/image)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/tools)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(mvdan.cc/gofumpt/format)

%description
dux-go provides shared Go libraries for desktop integration, Wayland, D-Bus,
IPC, HTTP APIs, logging, and file handling used by DankMaterialShell and the
Dux Labs tool suite.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
