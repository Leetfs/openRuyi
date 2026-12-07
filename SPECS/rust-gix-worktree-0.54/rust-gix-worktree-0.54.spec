# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree
%global full_version 0.54.0
%global pkgname gix-worktree-0.54

Name:           rust-gix-worktree-0.54
Version:        0.54.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:92399ed66f259592050c6ed9dc80105e095a2f8e87e6b83d98aa2e21d8e27036
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-glob-0.26/default) >= 0.26.1
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-ignore-0.21/default) >= 0.21.1
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree"

%package     -n %{name}+attributes
Summary:        The gitoxide project for shared worktree related types and utilities - feature "attributes" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-attributes-0.33/default) >= 0.33.2
Requires:       crate(gix-validate-0.11/default) >= 0.11.2
Provides:       crate(%{pkgname}/attributes) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+attributes
This metapackage enables feature "attributes" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+document-features
Summary:        The gitoxide project for shared worktree related types and utilities - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-features
Summary:        The gitoxide project for shared worktree related types and utilities - feature "gix-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Provides:       crate(%{pkgname}/gix-features) = %{version}

%description -n %{name}+gix-features
This metapackage enables feature "gix-features" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        The gitoxide project for shared worktree related types and utilities - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        The gitoxide project for shared worktree related types and utilities - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(gix-attributes-0.33/serde) >= 0.33.2
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(gix-ignore-0.21/serde) >= 0.21.1
Requires:       crate(gix-index-0.53/serde) >= 0.53.0
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project for shared worktree related types and utilities - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project for shared worktree related types and utilities - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
