# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name vergen-gitcl
%global full_version 10.0.1
%global pkgname vergen-gitcl-10

Name:           rust-vergen-gitcl-10
Version:        10.0.1
Release:        %autorelease
Summary:        Rust crate "vergen-gitcl"
License:        MIT OR Apache-2.0
URL:            https://github.com/rustyhorde/vergen
#!RemoteAsset:  sha256:23d9fead6d7c515ac3a658e1a65d36925525d5cfdea414e27eb99b99ffd92bfa
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(bon-3/default) >= 3.9.3
Requires:       crate(rustversion-1) >= 1.0.22
Requires:       crate(time-0.3/default) >= 0.3.51
Requires:       crate(time-0.3/formatting) >= 0.3.51
Requires:       crate(time-0.3/local-offset) >= 0.3.51
Requires:       crate(time-0.3/parsing) >= 0.3.51
Requires:       crate(vergen-10) >= 10.0.1
Requires:       crate(vergen-lib-10/default) >= 10.0.1
Requires:       crate(vergen-lib-10/git) >= 10.0.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/allow-remote) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "vergen-gitcl"

%package     -n %{name}+build
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "build"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/build) >= 10.0.1
Provides:       crate(%{pkgname}/build) = %{version}

%description -n %{name}+build
This metapackage enables feature "build" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cargo
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "cargo"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/cargo) >= 10.0.1
Provides:       crate(%{pkgname}/cargo) = %{version}

%description -n %{name}+cargo
This metapackage enables feature "cargo" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cargo-metadata
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "cargo_metadata"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/cargo-metadata) >= 10.0.1
Provides:       crate(%{pkgname}/cargo-metadata) = %{version}

%description -n %{name}+cargo-metadata
This metapackage enables feature "cargo_metadata" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+emit-and-set
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "emit_and_set"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-lib-10/emit-and-set) >= 10.0.1
Requires:       crate(vergen-lib-10/git) >= 10.0.1
Provides:       crate(%{pkgname}/emit-and-set) = %{version}

%description -n %{name}+emit-and-set
This metapackage enables feature "emit_and_set" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustc
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "rustc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/rustc) >= 10.0.1
Provides:       crate(%{pkgname}/rustc) = %{version}

%description -n %{name}+rustc
This metapackage enables feature "rustc" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+si
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "si"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/si) >= 10.0.1
Provides:       crate(%{pkgname}/si) = %{version}

%description -n %{name}+si
This metapackage enables feature "si" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unstable
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "unstable"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-10/unstable) >= 10.0.1
Requires:       crate(vergen-lib-10/git) >= 10.0.1
Requires:       crate(vergen-lib-10/unstable) >= 10.0.1
Provides:       crate(%{pkgname}/unstable) = %{version}

%description -n %{name}+unstable
This metapackage enables feature "unstable" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vcs-info
Summary:        Generate 'cargo:rustc-env' instructions via 'build.rs' for use in your code via the 'env!' macro - feature "vcs_info"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vergen-lib-10/git) >= 10.0.1
Requires:       crate(vergen-lib-10/vcs-info) >= 10.0.1
Provides:       crate(%{pkgname}/vcs-info) = %{version}

%description -n %{name}+vcs-info
This metapackage enables feature "vcs_info" for the Rust vergen-gitcl crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
