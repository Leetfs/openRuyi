# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           huh
%define go_import_path  github.com/charmbracelet/huh
# Example binaries import additional demo packages outside library dependencies.
%define go_test_exclude_glob %{go_import_path}/examples*

Name:           go-github-charmbracelet-huh
Version:        0.7.0
Release:        %autorelease
Summary:        Components to build terminal-based forms and prompts in Go
License:        MIT
URL:            https://github.com/charmbracelet/huh
#!RemoteAsset:  sha256:ffa721bdbdd5df66b1f3e39e7309b375281696eb250f22181f133e1d06887ea1
Source0:        https://github.com/charmbracelet/huh/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/catppuccin/go)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/mitchellh/hashstructure/v2)
BuildRequires:  go(github.com/muesli/termenv)

Provides:       go(github.com/charmbracelet/huh) = %{version}

Requires:       go(github.com/catppuccin/go)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/mitchellh/hashstructure/v2)
Requires:       go(github.com/muesli/termenv)

%description
huh provides interactive terminal form and prompt components built on top of
Bubble Tea and Lip Gloss.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
