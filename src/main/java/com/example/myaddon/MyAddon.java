package com.example.myaddon;

import me.lidan.cavecrawlers.CaveCrawlers;
import me.lidan.cavecrawlers.items.abilities.ClickAbility;
import org.bukkit.Particle;
import org.bukkit.entity.Player;
import org.bukkit.event.player.PlayerEvent;
import org.bukkit.plugin.java.JavaPlugin;

public final class MyAddon extends JavaPlugin {
    @Override
    public void onEnable() {
        CaveCrawlers.getAPI().getAbilityAPI().registerAbility("SPARK", // the ID you pass to /cc item edit ability
                new ClickAbility("Spark", "Create a burst of particles", 10, 1000) {
                    @Override
                    protected boolean useAbility(PlayerEvent event) {
                        Player player = event.getPlayer();
                        player.getWorld().spawnParticle(Particle.END_ROD,
                                player.getEyeLocation(), 12, 0.3, 0.3, 0.3, 0);
                        return true;
                    }
                });
    }
}
