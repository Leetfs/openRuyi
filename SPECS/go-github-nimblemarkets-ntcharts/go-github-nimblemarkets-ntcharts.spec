# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ntcharts
%define go_import_path  github.com/NimbleMarkets/ntcharts
# Example binaries import additional demo packages outside library dependencies.
%define go_test_exclude_glob %{go_import_path}/examples*

Name:           go-github-nimblemarkets-ntcharts
Version:        0.5.2
Release:        %autorelease
Summary:        Terminal charting library for Bubble Tea and Go TUIs
License:        MIT
URL:            https://github.com/NimbleMarkets/ntcharts
#!RemoteAsset:  sha256:216f859ee545339b1e6c729463d6c0dc763d73be20db21c7cea605a0b49fbf2c
Source0:        https://github.com/NimbleMarkets/ntcharts/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/lrstanley/bubblezone)

Provides:       go(github.com/NimbleMarkets/ntcharts) = %{version}

Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/lrstanley/bubblezone)

%description
ntcharts is a Go terminal charting library providing canvas, bar chart, line
chart, time-series, and sparkline widgets for Bubble Tea applications.

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
