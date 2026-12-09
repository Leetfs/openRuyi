# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           beeep
%define go_import_path  github.com/gen2brain/beeep
%define commit_id       9c006672e7f4051844d5696b32db98b78abb7262

Name:           go-github-gen2brain-beeep
Version:        0+git20261209.9c00667
Release:        %autorelease
Summary:        Cross-platform library for desktop notifications and beeps
License:        BSD-2-Clause
URL:            https://github.com/gen2brain/beeep
#!RemoteAsset:  sha256:f7fc372e5edf546aa5c9b5ddbea7c2b9b0aeceabecb51404abc782ffb610d5e6
Source0:        https://github.com/gen2brain/beeep/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}
# Compile tests without invoking desktop notifications or audio in headless build roots.
BuildOption(check):  -run '^$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/godbus/dbus/v5)

Provides:       go(github.com/gen2brain/beeep) = %{version}

Requires:       go(github.com/godbus/dbus/v5)

%description
beeep provides a cross-platform Go library for sending desktop notifications,
alerts, and system beeps.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
