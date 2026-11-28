# oldQ -> [(q, a, why, [distractors]), (q, a, why, [distractors])]
SPLITS = {
"What is the longest a Washington falconry permit can be valid, and on what date does it expire?": [
 ("What is the longest a Washington falconry permit can be valid?","2 years.","Washington issues falconry permits for up to 2 years at a time, so you renew at least every other year.",["1 year.","3 years.","5 years."]),
 ("On what date does a Washington falconry permit expire?","December 31.","Permits run to the end of the calendar year, so a permit expires on December 31 of its final year.",["March 31.","June 30.","On the anniversary of the day it was issued."])],
"How many wild eagles may an approved Master falconer possess, and which species?": [
 ("How many wild eagles may an approved Master falconer possess?","Up to 3, and each one counts toward the 5-wild-raptor limit.","Eagles aren't extra birds on top of the limit. A Master falconer approved for eagles may hold up to 3, and each counts toward the 5 wild raptors allowed.",["1, in addition to the 5-wild-raptor limit.","2, in addition to the 5-wild-raptor limit.","5, and they don't count toward any other limit."]),
 ("Which eagle species may an approved Master falconer possess?","Golden eagle, white-tailed eagle, or Steller's sea-eagle.","Only those three species are allowed. Bald eagles can't be used in falconry.",["Bald eagle or golden eagle.","Any eagle species, including the bald eagle.","Golden eagle only."])],
"Who decides how many peregrine falcons may be captured in Washington, and where?": [
 ("Who decides how many peregrine falcons may be captured in Washington?","The WDFW director.","Washington's peregrine take is set by the WDFW director, not by the legislature or a falconry club.",["The Washington State Legislature.","The U.S. Fish and Wildlife Service, directly.","The Washington Falconers Association."]),
 ("What must the WDFW director follow when setting Washington's peregrine capture limit?","Federal rules and Pacific Flyway Council actions.","Peregrines are migratory birds, so the state's number has to fit within federal rules and the Pacific Flyway Council's harvest decisions.",["The Washington Falconers Association's recommendations only.","Nothing. The director sets it freely each year.","Canadian provincial quotas."])],
"If your raptor is stolen, whom must you notify and how fast?": [
 ("If your raptor is stolen, whom must you notify?","WDFW and the USFWS Regional Law Enforcement office.","Theft goes to both the state agency and federal law enforcement, because both regulate your bird.",["Only your local police department.","Only your sponsor.","Only the USFWS migratory bird permit office."]),
 ("How soon must you report a stolen raptor?","Within 10 days.","You have 10 days to report the theft to WDFW and the USFWS Regional Law Enforcement office.",["Within 24 hours.","Within 5 days.","Within 30 days."])],
"How long may a non-permittee care for your raptor, and with what restrictions?": [
 ("How long may someone without a falconry permit care for your raptor?","Up to 45 consecutive days.","A non-permittee may look after your bird for up to 45 days in a row, for example while you travel.",["Up to 10 consecutive days.","Up to 30 consecutive days.","Up to 90 consecutive days."]),
 ("What restrictions apply when a non-permittee cares for your raptor?","The bird stays at your facilities, and they may not fly it.","The caretaker only maintains the bird. It stays in your inspected facilities and isn't flown.",["They may fly it, but not hunt with it.","They may take it home if their facility is inspected.","None, as long as you leave written permission."])],
"Which class may conduct abatement on their own, and which only as subpermittees?": [
 ("Which falconry class may conduct abatement on its own?","Master falconers.","Only Master falconers can hold an abatement permit and work on their own.",["General falconers.","General and Master falconers.","Any class, with the sponsor's approval."]),
 ("Which falconry classes may conduct abatement only as subpermittees?","General and Apprentice falconers.","General and Apprentice falconers can help with abatement, but only as subpermittees under a permit holder.",["Apprentice falconers only.","General falconers only. Apprentices may not take part.","None. Every class may conduct abatement on its own."])],
"Maximum number of accidental kills of designated species per license year? What else is required after one?": [
 ("Maximum number of accidental kills of designated species per license year?","5.","Up to 5 accidental kills of designated species are tolerated in a license year.",["1.","3.","10."]),
 ("What must you do after your bird accidentally kills a designated species?","Stop hunting for the day.","After any accidental kill of a designated species, you're done hunting for that day.",["Nothing, as long as it was accidental.","Stop hunting for the rest of the season.","Stop hunting for 30 days."])],
"Scientific name of the prairie falcon, and its key field mark?": [
 ("Scientific name of the prairie falcon?","Falco mexicanus.","Falco is the falcon genus. The species name mexicanus reflects a range that reaches into Mexico.",["Falco columbarius.","Falco rusticolus.","Falco sparverius."]),
 ("Key field mark of the prairie falcon?","Dark 'armpits' (axillaries) visible in flight.","From below, a prairie falcon shows dark patches where the wing meets the body. No other North American falcon has them.",["A bold black hood and thick mustache mark.","A rusty red tail.","Two black stripes on a blue-gray head."])],
"Scientific name of the Harris's hawk, and what's unusual about it?": [
 ("Scientific name of the Harris's hawk?","Parabuteo unicinctus.","Harris's hawk is in its own genus, Parabuteo, separate from the true buteos.",["Buteo jamaicensis.","Buteo regalis.","Accipiter cooperii."]),
 ("What's unusual about the Harris's hawk?","It hunts cooperatively in family groups, so it's very social.","Few raptors hunt as a team. That social nature is why Harris's hawks are so popular in falconry.",["It hunts mostly at night.","It hovers in place like a kestrel.","It feeds mainly on fish."])],
"What is imprinting, and when does it happen?": [
 ("What is imprinting?","Learned identification with a species during a critical period early in life. A bird raised by people may imprint on humans.","A young bird learns what species it belongs to. If people raise it during that window, it may treat humans as its own kind.",["An inherited instinct present at hatching.","A bird's attachment to one territory.","Training a bird to come to the lure."]),
 ("When does imprinting happen?","From roughly 2 weeks old until fledging.","The critical window opens at about 2 weeks and closes around fledging, which is why eyas rearing needs care.",["In the egg, before hatching.","Only during the first 48 hours after hatching.","During the bird's first molt."])],
"What is a hood, and why is it used?": [
 ("What is a falconry hood?","A leather cap covering the bird's head and eyes.","A hood fits over the head and blocks the bird's sight. It's mostly used on falcons.",["A leather strap around the tarsus.","A cloth cover for the transport box.","A padded cap that protects the cere."]),
 ("Why is a hood used?","Darkness calms the bird during transport and handling.","A raptor that can't see stays calm, so hooding makes travel and handling safer for the bird and the falconer.",["To keep the bird warm in cold weather.","To stop the bird from eating too fast.","To protect the eyes from dust while hunting."])],
"When and how should you weigh your bird?": [
 ("When should you weigh your bird?","Every day at the same time, before feeding.","Weighing at the same time before food gives numbers you can compare from day to day.",["Once a week, after feeding.","Only before a hunt.","Whenever it looks thin."]),
 ("How should you weigh your bird?","On an accurate scale in grams, keeping a written record.","Grams catch small changes that matter in a small bird, and a written log shows trends.",["On a kitchen scale in pounds.","By feeling the keel, without a scale.","On a scale, without needing a record."])],
"What does 'flying free' mean, and when is a bird ready?": [
 ("What does 'flying free' mean?","Flying without a creance.","A bird flying free has no training line attached. It's the step after creance work.",["Flying with the jesses removed.","Flying from a high perch.","Flying without bells or telemetry."]),
 ("When is a bird ready to fly free?","When it comes instantly and reliably over the full creance length.","An instant, reliable response at the full creance length shows the bird will come back without a line.",["After its first week of training.","When it reaches its maximum weight.","As soon as it eats on the glove."])],
"What is hypoglycemia in a raptor, and who's most at risk?": [
 ("What is hypoglycemia in a raptor?","Dangerously low blood sugar from too little food or weight dropped too fast. It causes weakness, falling, or seizures.","Too little food, or weight dropped too fast, lets blood sugar crash. The bird becomes weak, falls, or has seizures.",["An infection of the crop.","A fungal infection of the air sacs.","Overheating from too much exercise."]),
 ("Which raptors are most at risk of hypoglycemia?","Small raptors such as kestrels, merlins and sharp-shins.","Small birds burn energy quickly and have little reserve, so a missed meal hits them hardest.",["Eagles.","Large buteos such as red-tails.","Large owls."])],
"What causes 'pinched-off' or broken feathers, and how is a broken flight feather fixed?": [
 ("What causes 'pinched-off' or broken feathers?","Stress bars, accidents, or poor housing.","Weak spots from stress bars, collisions, and cramped or rough housing all lead to damaged feathers.",["Too much bathing.","A high-fat diet.","Normal molting."]),
 ("How is a broken flight feather fixed?","By imping.","Imping joins a replacement feather to the broken shaft, so the bird can fly well before its next molt.",["By coping.","By casting.","By waiting for it to grow back in a week."])],
"What common vice do kestrels have, and how is it fixed?": [
 ("What common vice do kestrels have?","Carrying prey away.","Kestrels tend to fly off with their prey instead of staying on it.",["Screaming for food.","Bating constantly.","Eating their jesses."]),
 ("How is a kestrel's habit of carrying prey fixed?","With consistent training.","Consistent training teaches the bird to stay on its kill.",["It can't be fixed.","By clipping its flight feathers.","By flying it at a higher weight."])],
"Where does the word 'yarak' come from, and which birds rarely show it?": [
 ("What does 'yarak' mean, and where does the word come from?","An East Indian (Persian) term for intense readiness to kill.","A bird in yarak is keen, alert and ready to hunt. The word came into falconry from the East.",["An Old English word for a hawk's perch.","An Arabic word for a hood.","A Dutch word for a trap."]),
 ("Which birds rarely enter yarak?","Falcons and owls. It's mostly an accipiter state.","Yarak is classic accipiter behavior. Falcons and owls rarely show it.",["Accipiters.","Goshawks.","Sharp-shinned hawks."])],
"Traditional perch for an accipiter, and who designed the tail-saver perch?": [
 ("Traditional perch for an accipiter?","The ring perch.","Accipiters traditionally sit on a ring perch, which suits their grip and long tails.",["The block perch.","The shelf perch.","The screen perch."]),
 ("Who designed the tail-saver perch?","Heinz Meng.","Heinz Meng designed the tail-saver perch to protect long tail feathers.",["Frank Beebe.","Harold Webster.","Tom Cade."])],
"Where does a bewit go, and where do zip-ties go?": [
 ("Where does a bewit go?","On the tarsus above the jess, where it holds the bell.","A bewit is a small strap that fastens the bell to the leg, above the jess.",["Through the swivel, between the jess and leash.","Around the neck.","On the tail, holding a tail-mount transmitter."]),
 ("Where may plastic zip-ties be used on a raptor?","On the Aylmeri anklet, never directly on the leg.","A zip-tie can secure gear to the leather anklet. Directly on the leg it can cut in and injure the bird.",["Directly around the leg.","Around the toes, to hold a bell.","Nowhere. Zip-ties are banned in falconry."])],
"What is a mist net, and where did it come from?": [
 ("What is a mist net?","A fine, nearly invisible net with pockets that trap birds.","A mist net is hard for birds to see, and its pockets catch them when they fly in.",["A heavy net thrown over a perched bird.","A net hung over a mews to keep birds in.","A spring-loaded net that snaps shut over bait."]),
 ("Where did the mist net originally come from?","Japan and China, where it was first made of human hair.","The first mist nets were woven from human hair in Japan and China.",["Medieval England, made of linen.","North America, made of horsehair.","Persia, made of silk."])],
"Where does aspergillosis fungus come from, and is it contagious?": [
 ("Where does the aspergillosis fungus come from?","Damp organic matter such as hay and straw.","Aspergillus thrives in damp organic matter. Moldy hay and straw are common sources.",["Raw poultry meat.","Wild pigeons' droppings only.","Rusty perches and equipment."]),
 ("Is aspergillosis contagious between birds?","No. It isn't passed from bird to bird.","Birds catch it by breathing in spores from their surroundings, not from each other.",["Yes, through shared baths.","Yes, through the air between nearby birds.","Yes, through shared perches."])],
"Who is most susceptible to coccidiosis, and how does it spread?": [
 ("Which raptors are most susceptible to coccidiosis?","Young birds.","Young birds have less immunity, so coccidiosis hits them hardest.",["Old birds.","Molting adults.","Birds kept indoors."]),
 ("How does coccidiosis spread?","Through infected mutes and contaminated soil. The oocysts survive a long time in the environment.","The parasite passes out in mutes and lasts a long time in soil, so cleanliness is the main defense.",["Through mosquito bites.","Only by eating infected pigeons.","Through the air from other birds."])],
"What is metabolic bone disease and who gets it most?": [
 ("What is metabolic bone disease?","Weak, bending bones from a calcium/phosphorus/vitamin D imbalance, often on a meat-only diet.","Meat alone lacks the calcium that bones need, so bones grow soft and bend.",["A bacterial bone infection.","A broken bone that heals out of line.","Bone damage from lead poisoning."]),
 ("Which raptors get metabolic bone disease most often?","Downy eyases.","Fast-growing chicks need the most calcium. Fed meat without bone, they're the first to develop it.",["Old adult birds.","Molting adults.","Passage birds."])],
"What is 'stargazing' and what causes it?": [
 ("What is 'stargazing' in a raptor?","The head held up and back over the shoulders, from brain damage.","A stargazing bird holds its head tipped back as if looking at the sky. It's a sign of brain damage.",["Staring at the sky while waiting on.","Sitting with its eyes closed in the sun.","Bobbing the head to judge distance."]),
 ("What usually causes stargazing?","Thiamine (B1) or vitamin D3 deficiency.","Too little thiamine or vitamin D3 damages the nervous system. Diet is usually the cause.",["Too much calcium.","Overfeeding.","Lead in the diet."])],
"How is lead poisoning treated, and are raptors resistant to lead?": [
 ("How is lead poisoning treated in a raptor?","With chelation therapy from a vet, plus supportive care.","Chelation drugs bind the lead so the body can clear it, and supportive care keeps the bird going meanwhile.",["With antibiotics.","With a fasting period.","By casting the lead up with extra fur."]),
 ("Are raptors resistant to lead poisoning?","No. Raptors are NOT resistant to lead.","Raptors are poisoned by lead fragments in prey, such as shot game, and are not protected against it.",["Yes, their stomach acid neutralizes it.","Yes, they cast out lead with the pellet.","Only eagles are resistant."])],
"What do tapeworm segments look like in mutes, and what treats them?": [
 ("What do tapeworm segments look like in mutes?","Like grains of rice.","Tapeworm segments pass in the mutes and look like small grains of rice.",["Like fine red threads.","Like green slime.","Like black specks."]),
 ("What treats tapeworms in raptors?","Praziquantel. Rodents are the intermediate host.","Praziquantel kills tapeworms. Birds pick them up by eating infected rodents.",["Piperazine.","Ivermectin.","Antibiotics."])],
"What treats roundworms, and what's a clue to them?": [
 ("What treats roundworms in raptors?","Piperazine or fenbendazole.","Both are standard dewormers for roundworms.",["Praziquantel.","Antibiotics.","Antifungal drugs."]),
 ("What's a clue that a raptor has roundworms?","Watery mutes with a normal appetite.","A bird that eats normally but passes watery mutes may be carrying roundworms.",["Rice-like segments in the mutes.","A stuck crop.","Swollen feet."])],
"Rabbit, pigeon or duck: which is richest, and which is leanest?": [
 ("Rabbit, pigeon or duck: which are the rich, energy-dense meats?","Pigeon and duck. They're dark meat, so feed less.","Dark meat carries more energy per bite, so a smaller portion of pigeon or duck keeps weight up.",["Rabbit only.","Rabbit and duck.","Rabbit and pigeon."]),
 ("Rabbit, pigeon or duck: which is the leanest?","Rabbit. It's lean, pale meat, so feed more.","Rabbit gives less energy per gram, so a bird needs a larger portion to hold weight.",["Duck.","Pigeon.","They're all equally lean."])],
}
SPLITS2 = {
"Average weights of male vs. female red-tailed hawks?": [
 ("Average weight of a male red-tailed hawk?","About 34 oz (roughly 26–44 oz).","Males are the smaller sex. Weight is the main way to sex a red-tail, because the plumage looks the same.",["About 20 oz (roughly 15–25 oz).","About 49 oz (roughly 36–70 oz).","About 60 oz (roughly 50–75 oz)."]),
 ("Average weight of a female red-tailed hawk?","About 49 oz (roughly 36–70 oz).","As in most raptors, the female is the larger bird. Weight is the main way to sex a red-tail.",["About 34 oz (roughly 26–44 oz).","About 25 oz (roughly 20–30 oz).","About 80 oz (roughly 70–90 oz)."])],
"Red-tail nesting facts: incubation and fledging?": [
 ("How long do red-tailed hawks incubate their eggs?","About 30 days, shared by both parents.","Both parents take turns on the eggs for about a month.",["About 14 days, by the female only.","About 45 days, shared by both parents.","About 21 days, by the male only."]),
 ("At what age do young red-tailed hawks leave the nest?","At about 45 days (6 weeks). About two young fledge per nest on average.","Young red-tails leave the nest at about 6 weeks, and an average nest fledges about two young.",["At about 3 weeks.","At about 10 weeks.","At about 4 months."])],
"Red-tail hunting style and best quarry?": [
 ("What is the red-tailed hawk's hunting style?","Perch-and-wait, with a very powerful grip.","A red-tail sits on a high perch watching for prey, then drops onto it and holds on with a very strong grip.",["High stoops from far above, like a peregrine.","Fast chases through dense cover, like an accipiter.","Hovering in place, like a kestrel."]),
 ("What is the red-tailed hawk's best quarry?","Rabbits and other ground quarry.","Its perch-and-wait style and strong feet suit rabbits, squirrels and other ground quarry.",["Ducks taken in the air.","Small songbirds.","Pheasant flushed in open country."])],
"Peregrine incubation and fledging times?": [
 ("How long do peregrine falcons incubate their eggs?","About 33–34 days.","Peregrine eggs take a little over a month to hatch.",["About 21 days.","About 28 days.","About 45 days."]),
 ("At what age do young peregrines fledge?","At about 6–7 weeks.","Young peregrines leave the nest ledge at about 6 to 7 weeks old.",["At about 3 weeks.","At about 4 weeks.","At about 10–12 weeks."])],
}
