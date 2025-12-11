Yocto build (prototype)

Quick commands to prepare and run a dry-run bitbake inside the Docker environment:

```bash
# Build the docker image (one-time)
./scripts/docker-build.sh

# Start an interactive container
# (this will run a shell; from there run the next commands)
# or run commands directly via docker run

# Prepare the build dir and conf files
bash ./scripts/setup-yocto.sh

# Do a bitbake dry-run to verify configuration
BITBAKE_DRY_RUN=1 bash ./scripts/build-yocto.sh

# To perform a real build (long):
# bash ./scripts/build-yocto.sh
```

Note: CI runs a bitbake dry-run to validate the setup quickly. Full builds are expected to be run locally or in dedicated CI runners with sufficient time and disk space.
