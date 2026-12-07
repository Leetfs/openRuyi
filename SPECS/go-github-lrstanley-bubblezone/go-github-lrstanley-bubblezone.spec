# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bubblezone
%define go_import_path  github.com/lrstanley/bubblezone
# Example binaries import additional demo packages outside library dependencies.
%define go_test_exclude_glob %{go_import_path}/examples*

Name:           go-github-lrstanley-bubblezone
Version:        1.0.0
Release:        %autorelease
Summary:        Easy mouse event tracking for Bubble Tea components
License:        MIT
URL:            https://github.com/lrstanley/bubblezone
#!RemoteAsset:  sha256:747a860185978c72a39ca66772b44d641016cec7ea8414b8458f60cfbd7c630d
Source0:        https://github.com/lrstanley/bubblezone/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/muesli/ansi)

Provides:       go(github.com/lrstanley/bubblezone) = %{version}

Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/muesli/ansi)

%description
bubblezone enables mouse zone tracking and hit testing across arbitrary Bubble
Tea terminal UI components using invisible ANSI markers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
