# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-diff
%global full_version 0.65.0
%global pkgname gix-diff-0.65

Name:           rust-gix-diff-0.65
Version:        0.65.0
Release:        %autorelease
Summary:        Rust crate "gix-diff"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:92c6d56c94edf92d78203a1cd416f770e35e10b6955ede6b9d7d0c22ff88a5f3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-diff"

%package     -n %{name}+blob
Summary:        Calculate differences between various git objects - feature "blob"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-command-0.9/default) >= 0.9.1
Requires:       crate(gix-filter-0.32/default) >= 0.32.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-imara-diff-0.2/default) >= 0.2.3
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-tempfile-23/default) >= 23.0.0
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(gix-traverse-0.59/default) >= 0.59.0
Requires:       crate(gix-worktree-0.54/attributes) >= 0.54.0
Provides:       crate(%{pkgname}/blob) = %{version}

%description -n %{name}+blob
This metapackage enables feature "blob" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Calculate differences between various git objects - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blob) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Calculate differences between various git objects - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+index
Summary:        Calculate differences between various git objects - feature "index"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-attributes-0.33/default) >= 0.33.2
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Requires:       crate(gix-pathspec-0.18/default) >= 0.18.1
Provides:       crate(%{pkgname}/index) = %{version}

%description -n %{name}+index
This metapackage enables feature "index" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Calculate differences between various git objects - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(gix-index-0.53/serde) >= 0.53.0
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Calculate differences between various git objects - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Calculate differences between various git objects - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wasm
Summary:        Calculate differences between various git objects - feature "wasm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(getrandom-0.4/wasm-js) >= 0.4.0
Provides:       crate(%{pkgname}/wasm) = %{version}

%description -n %{name}+wasm
This metapackage enables feature "wasm" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
