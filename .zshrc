PROMPT='%(?.%F{green}√.%F{red}x%?)%f %B%n@%m%b %3~ %# '

#### Options
setopt NO_CASE_GLOB
setopt AUTO_CD
setopt CORRECT
#setopt CORRECT_ALL
# verify history substitutions
setopt HIST_VERIFY
# share history across multiple zsh sessions
# setopt SHARE_HISTORY
# append to history
setopt APPEND_HISTORY
# adds commands as they are typed, not at shell exit
#setopt INC_APPEND_HISTORY
# expire duplicates first
#setopt HIST_EXPIRE_DUPS_FIRST
# do not store duplications
setopt HIST_IGNORE_DUPS
#ignore duplicates when searching
#setopt HIST_FIND_NO_DUPS
# removes blank lines from history
setopt HIST_REDUCE_BLANKS

#### Autoloads
# Use a better autocomplete
autoload -Uz compinit && compinit
# use compinstall to customize it
autoload -U select-word-style
select-word-style bash

#### Compdef
#% compdef _gnu_generic <command>
compdef _gnu_generic zed

#### ZStyle
# partial completion suggestions
zstyle ':completion:*' list-suffixes
zstyle ':completion:*' expand suffix accept-exact-dirs
#### Extra help
## Reset shell to default settings
#    emulate -LR zsh
## List default settings
#    emulate -lLR zsh
#
## to just list the function names
# % functions +
#
## Enable debugging for functions
# % functions -t $funcname
#
## Important files in /usr/share/zsh/$VER
#
# % swift package completion-tool generate-zsh-script >_swift
#
## Links
# https://scriptingosx.com/2019/06/moving-to-zsh/
# https://github.com/rothgar/mastering-zsh
#

source /opt/homebrew/share/ocio/setup_ocio.sh
source $HOME/.zsh-env
source $HOME/.zsh-aliases
source $HOME/.config/op/plugins.sh

# Added by LM Studio CLI (lms)
export PATH="$PATH:/Users/ben/.lmstudio/bin"

#. "$HOME/.langflow/uv/env"
