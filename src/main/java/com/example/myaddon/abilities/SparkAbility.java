package com.example.myaddon.abilities;

import me.lidan.cavecrawlers.items.abilities.ClickAbility;
import org.bukkit.Particle;
import org.bukkit.entity.Player;
import org.bukkit.event.player.PlayerEvent;

public class SparkAbility extends ClickAbility {
    public SparkAbility() {
        super("Spark", "Create a burst of particles", 10, 1000);
    }

    @Override
    protected boolean useAbility(PlayerEvent event) {
        Player player = event.getPlayer();
        player.getWorld().spawnParticle(Particle.END_ROD,
                player.getEyeLocation(), 12, 0.3, 0.3, 0.3, 0);
        return true;
    }
}
