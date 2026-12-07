# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-submodule
%global full_version 0.32.0
%global pkgname gix-submodule-0.32

Name:           rust-gix-submodule-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "gix-submodule"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:a7f9f594f7cbda0b38ba6b633b3e9a7b7901acdc5d27bc186a16633800cd1ac8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-config-0.58/default) >= 0.58.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-pathspec-0.18/default) >= 0.18.1
Requires:       crate(gix-refspec-0.43/default) >= 0.43.0
Requires:       crate(gix-url-0.36/default) >= 0.36.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-submodule"

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing git submodules - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-refspec-0.43/sha1) >= 0.43.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-submodule crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing git submodules - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-refspec-0.43/sha256) >= 0.43.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-submodule crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
