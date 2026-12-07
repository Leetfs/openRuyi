# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-ref
%global full_version 0.65.0
%global pkgname gix-ref-0.65

Name:           rust-gix-ref-0.65
Version:        0.65.0
Release:        %autorelease
Summary:        Rust crate "gix-ref"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:9bbfbce1dfd7d7f8469ddef6d3518376aff664348f153cbe0fc3e58ef993d24e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-actor-0.41/default) >= 0.41.1
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/walkdir) >= 0.48.1
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-lock-23/default) >= 23.0.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-tempfile-23) >= 23.0.0
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(gix-validate-0.11/default) >= 0.11.2
Requires:       crate(memmap2-0.9/default) >= 0.9.10
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-ref"

%package     -n %{name}+document-features
Summary:        Handle git references - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.1
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Handle git references - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/walkdir) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Handle git references - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-actor-0.41/serde) >= 0.41.1
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Handle git references - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Handle git references - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
