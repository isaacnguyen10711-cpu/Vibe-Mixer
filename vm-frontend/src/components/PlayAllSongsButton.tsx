type PlayAllSongsButtonProps = {
    onClick: () => void;
};

function PlayAllSongsButton(props: PlayAllSongsButtonProps) {
    return (
        <button
            type="button"
            className="inline-flex min-h-12 w-32 items-center justify-center rounded-xl border-2 border-teal-700 bg-teal-600 px-2 py-2 text-sm font-semibold leading-tight text-white transition-colors duration-200 hover:cursor-pointer hover:border-teal-800 hover:bg-teal-700 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-teal-600 active:scale-95 md:w-38 md:text-base lg:py-3 lg:w-48 lg:text-lg"
            onClick={props.onClick}
        >
            Play All Songs
        </button>
    );
}

export default PlayAllSongsButton;
