# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name mlua-sys
%global full_version 0.13.0
%global pkgname mlua-sys-0.13

Name:           rust-mlua-sys-0.13
Version:        0.13.0
Release:        %autorelease
Summary:        Rust crate "mlua-sys"
License:        MIT
URL:            https://github.com/mlua-rs/mlua
#!RemoteAsset:  sha256:1631cda17bd6486410ab751d91f5fd4484f441589278cdad879eb3afc721a285
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1) >= 1.0.0
Requires:       crate(cfg-if-1) >= 1.0.0
Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(pkg-config-0.3) >= 0.3.17

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/external) = %{version}
Provides:       crate(%{pkgname}/lua51) = %{version}
Provides:       crate(%{pkgname}/lua52) = %{version}
Provides:       crate(%{pkgname}/lua53) = %{version}
Provides:       crate(%{pkgname}/lua54) = %{version}
Provides:       crate(%{pkgname}/lua55) = %{version}
Provides:       crate(%{pkgname}/luajit) = %{version}
Provides:       crate(%{pkgname}/luajit52) = %{version}
Provides:       crate(%{pkgname}/module) = %{version}

%description
Source code for takopackized Rust crate "mlua-sys"

%package     -n %{name}+lua-src
Summary:        Low level (FFI) bindings to Lua 5.5/5.4/5.3/5.2/5.1 (including LuaJIT) and Luau - feature "lua-src"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lua-src-551/default) >= 551.0.2
Provides:       crate(%{pkgname}/lua-src) = %{version}

%description -n %{name}+lua-src
This metapackage enables feature "lua-src" for the Rust mlua-sys crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+luajit-src
Summary:        Low level (FFI) bindings to Lua 5.5/5.4/5.3/5.2/5.1 (including LuaJIT) and Luau - feature "luajit-src"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(luajit-src-210/default) >= 210.7.0
Provides:       crate(%{pkgname}/luajit-src) = %{version}

%description -n %{name}+luajit-src
This metapackage enables feature "luajit-src" for the Rust mlua-sys crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+luau0-src
Summary:        Low level (FFI) bindings to Lua 5.5/5.4/5.3/5.2/5.1 (including LuaJIT) and Luau - feature "luau0-src" and 3 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(luau0-src-0.22/default) >= 0.22.0
Provides:       crate(%{pkgname}/luau) = %{version}
Provides:       crate(%{pkgname}/luau-codegen) = %{version}
Provides:       crate(%{pkgname}/luau-vector4) = %{version}
Provides:       crate(%{pkgname}/luau0-src) = %{version}

%description -n %{name}+luau0-src
This metapackage enables feature "luau0-src" for the Rust mlua-sys crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "luau", "luau-codegen", and "luau-vector4" features.

%package     -n %{name}+vendored
Summary:        Low level (FFI) bindings to Lua 5.5/5.4/5.3/5.2/5.1 (including LuaJIT) and Luau - feature "vendored"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/lua-src) = %{version}
Requires:       crate(%{pkgname}/luajit-src) = %{version}
Provides:       crate(%{pkgname}/vendored) = %{version}

%description -n %{name}+vendored
This metapackage enables feature "vendored" for the Rust mlua-sys crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
