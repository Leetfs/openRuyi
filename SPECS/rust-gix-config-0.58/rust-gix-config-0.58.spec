# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-config
%global full_version 0.58.0
%global pkgname gix-config-0.58

Name:           rust-gix-config-0.58
Version:        0.58.0
Release:        %autorelease
Summary:        Rust crate "gix-config"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:a29bf266c4cdaf759e535c24ad4ce655b987aeb6911075643403cc7cc5ade583
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-config-value-0.18/default) >= 0.18.1
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-glob-0.26/default) >= 0.26.1
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-ref-0.65/default) >= 0.65.0
Requires:       crate(gix-sec-0.14/default) >= 0.14.1
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18
Requires:       crate(unicode-bom-2/default) >= 2.0.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-config"

%package     -n %{name}+document-features
Summary:        Git-config file parser and editor from the gitoxide project - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Git-config file parser and editor from the gitoxide project - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-config-value-0.18/serde) >= 0.18.1
Requires:       crate(gix-glob-0.26/serde) >= 0.26.1
Requires:       crate(gix-ref-0.65/serde) >= 0.65.0
Requires:       crate(gix-sec-0.14/serde) >= 0.14.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Git-config file parser and editor from the gitoxide project - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.65/sha1) >= 0.65.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Git-config file parser and editor from the gitoxide project - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.65/sha256) >= 0.65.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
