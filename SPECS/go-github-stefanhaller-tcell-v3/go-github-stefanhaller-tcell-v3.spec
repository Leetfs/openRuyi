# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tcell
%define go_import_path  github.com/stefanhaller/tcell/v3
%define commit_id       c0ad184c2262bab02edc13beaa7ca523d5c33395

Name:           go-github-stefanhaller-tcell-v3
Version:        3.6.0+git20261209.c0ad184
Release:        %autorelease
Summary:        Cell-based terminal package for Go (stefanhaller fork)
License:        Apache-2.0
URL:            https://github.com/stefanhaller/tcell
#!RemoteAsset:  sha256:ea447f3d9fdf2fb78a49f4faf44e61f23a6407edc35cd7d3f56abfc37c4e44eb
Source0:        https://github.com/stefanhaller/tcell/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/clipperhouse/displaywidth)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/gdamore/encoding)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)

Provides:       go(github.com/stefanhaller/tcell/v3) = %{version}

Requires:       go(github.com/clipperhouse/displaywidth)
Requires:       go(github.com/clipperhouse/uax29/v2)
Requires:       go(github.com/gdamore/encoding)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)

%description
Tcell is a Go package that provides a cell-based view for text terminals.
This package provides the stefanhaller/tcell/v3 fork used by lazygit.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
